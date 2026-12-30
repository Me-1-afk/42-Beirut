from abc import ABC, abstractmethod
from typing import Any

class DataProcessor(ABC):
    def __init__(self) -> None:
        self._data: list[tuple[int, str]] = []
        self._rank: int = 0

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


def data_processor() -> None:
    num = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    print(f" Trying to validate input '42': {num.validate(42)}")
    print(f" Trying to validate input 'Hello': {num.validate("Hello")}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num.ingest("foo")
    except Exception as e:
        print(f" Got exception: {e}")

    print(" Processing data: [1, 2, 3, 4, 5]")
    try:
        num.ingest([1, 2, 3, 4, 5])
    except Exception as e:
        print(f" Got exception: {e}")
    print(" Extracting 3 values")
    index, numbr = num.output()
    print(f" Numeric value {index}: {numbr}")
    index, numbr = num.output()
    print(f" Numeric value {index}: {numbr}")
    index, numbr = num.output()
    print(f" Numeric value {index}: {numbr}")

    print("\nTesting Text Processor...")
    print(f" Trying to validate input '42': {text.validate(42)}")
    print(f" Processing data: ['Hello', 'Nexus', 'World']")
    try:
        text.ingest(['Hello', 'Nexus', 'World'])
    except Exception as error:
        print(f"Got exception: {error}")
    print(" Extracting 1 value...")
    index, texts = text.output()
    print(f" Text value {index}: {texts}")

    print("\nTesting Log Processor...")
    print(f" Trying to validate input 'Hello': {log.validate("Hello")}")

    print(" Processing data: [{'log_level': "
          "'NOTICE', 'log_message': 'Connection to server'}, "
          "{'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]")

    log_data = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server",
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!",
        },
    ]
    is_validated = log.validate(log_data)
    if is_validated:
        try:
            log.ingest(log_data)
        except Exception as error:
            print(f" Got exception: {error}")
    print(" Extracting 2 values...")
    rank, value = log.output()
    print(f" Log entry {rank}: {value}")
    rank, value = log.output()
    print(f" Log entry {rank}: {value}")


if __name__ == "__main__":
    data_processor()