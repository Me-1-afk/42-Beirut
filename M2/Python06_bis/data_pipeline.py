from abc import ABC, abstractmethod
from typing import Any, Protocol


class DataProcessor(ABC):
    def __init__(self, name: str) -> None:
        self._name = name
        self._data: list[tuple[int, str]] = []
        self._rank: int = 0

    def get_name(self) -> str:
        return self._name

    def get_processed(self) -> int:
        return self._rank

    def get_remaining(self) -> int:
        return len(self._data)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        return True

    @abstractmethod
    def ingest(self, data: Any) -> None:
        if isinstance(data, list):
            for i in data:
                if self.validate(i):
                    self._data.append((self._rank, str(i)))
                    self._rank += 1
                else:
                    continue
        elif self.validate(data):
            self._data.append((self._rank, str(data)))
            self._rank += 1
        else:
            raise Exception("Unknownerror")

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise Exception("No data or output")
        res = self._data[0]
        del self._data[0]
        return res


class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, (int, float)):
                    return False
            return True
        else:
            return False

    def ingest(self, data: Any) -> None:
        if isinstance(data, list):
            for i in data:
                if self.validate(i):
                    self._data.append((self._rank, str(i)))
                    self._rank += 1
                else:
                    continue
        elif self.validate(data):
            self._data.append((self._rank, str(data)))
            self._rank += 1
        else:
            raise Exception("Improper numeric data")


class TextProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, (str)):
            return True
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, (str)):
                    return False
            return True
        else:
            return False

    def ingest(self, data: Any) -> None:
        if isinstance(data, list):
            for i in data:
                if self.validate(i):
                    self._data.append((self._rank, i))
                    self._rank += 1
                else:
                    continue
        elif self.validate(data):
            self._data.append((self._rank, data))
            self._rank += 1
        else:
            raise Exception("Improper text data")


class LogProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__("Log Processor")

    def _validate_log(self, data: dict[Any, Any]) -> bool:
        if "log_level" not in data or "log_message" not in data:
            return False
        for key in data:
            if not isinstance(key, str):
                return False
            if not isinstance(data[key], str):
                return False
        return True

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return self._validate_log(data)
        elif isinstance(data, list):
            for i in data:
                if not isinstance(i, dict):
                    return False
                if not self._validate_log(i):
                    return False
            return True
        else:
            return False

    def ingest(self, data: Any) -> None:
        if isinstance(data, list):
            for i in data:
                if self.validate(i):
                    m = i["log_level"] + ": " + i["log_message"] 
                    self._data.append((self._rank, m))
                    self._rank += 1
                else:
                    continue
        elif self.validate(data):
            m = data["log_level"] + ": " + data["log_message"]
            self._data.append((self._rank, m))
            self._rank += 1
        else:
            raise Exception("Improper log data")


class DataStream(ABC):
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for i in stream:
            flag = False
            for n in self._processors:
                if n.validate(i):
                    n.ingest(i)
                    flag = True
                    break
            if not flag:
                print("DataStream error - Can't "
                      f"process element in stream: {i}")

    def print_processors_stats(self) -> None:
        if not self._processors:
            print("No processor found, no data")
            return
        for i in self._processors:
            print(f"{i.get_name()}: total {i.get_processed()} items "
                  f"processed, remaining {i.get_remaining()} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for i in self._processors:
            done: list[tuple[int, str]] = []
            count = min(nb, i.get_remaining())

            for _ in range(count):
                done.append(i.output())

            if done:
                plugin.process_output(done)


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVExporter(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        res = ",".join(str(d[1]) for d in data)
        print("CSV Output")
        print(res)


class JSONExporter(ExportPlugin):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        items: list[str] = []
        for rank, value in data:
            items.append(f'"item_{rank}": "{value}"')
        print("JSON Output:")
        print("{" + ", ".join(items) + "}")


def data_pipeline() -> None:
    print("=== Code Nexus - Data Pipeline ===")
    print()
    print("Initialize Data Stream...")
    data_stream = DataStream()
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()
    print()
    print("Registering Processors")
    numeric_processor = NumericProcessor()
    text_processor = TextProcessor()
    log_processor = LogProcessor()
    data_stream.register_processor(numeric_processor)
    data_stream.register_processor(text_processor)
    data_stream.register_processor(log_processor)
    print()
    print("Send first batch of data on stream: "
          "['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', '"
          "log_message': 'Telnet access! Use ssh instead'}, {'log_level': "
          "'INFO', 'log_message': 'User wil is "
          "connected'}], 42, ['Hi', 'five']]")
    data_stream.process_stream(['Hello world', [3.14, -1, 2.71],
                               [{'log_level': 'WARNING', 'log_message':
                                   'Telnet access! Use ssh instead'},
                                {'log_level': 'INFO', 'log_message':
                                    'User wil is connected'}],
                               42, ['Hi', 'five']])
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()
    print()
    csv_plugin = CSVExporter()
    json_plugin = JSONExporter()
    print("Send 3 processed data from each processor to a CSV plugin:")
    data_stream.output_pipeline(3, csv_plugin)
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()
    print()
    print("Send another batch of data: [21, "
          "['I love AI', 'LLMs are wonderful',"
          " 'Stay healthy'], [{'log_level': "
          "'ERROR', 'log_message': "
          "'500 server crash'}, {'log_level': 'NOTICE',"
          " 'log_message': 'Certificate expires in 10 days'}],"
          " [32, 42, 64, 84, 128, 168], 'World hello']")
    data_stream.process_stream([21, ['I love AI',
                                     'LLMs are wonderful', 'Stay healthy'],
                                [{'log_level': 'ERROR',
                                  'log_message': '500 server crash'},
                                 {'log_level': 'NOTICE', 'log_message':
                                     'Certificate expires in 10 days'}],
                                [32, 42, 64, 84, 128, 168], 'World hello'])
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    data_stream.output_pipeline(5, json_plugin)
    print()
    print("== DataStream statistics ==")
    data_stream.print_processors_stats()


if __name__ == "__main__":
    data_pipeline()
