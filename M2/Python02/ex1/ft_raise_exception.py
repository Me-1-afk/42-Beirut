def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    try:
        if temp > 40:
            raise Exception(
                f"{temp}°C is too hot for plants (max 40°C)"
            )
        elif temp < 0:
            raise Exception(
                f"{temp}°C is too cold for plants (min 0°C)"
            )
    except Exception as error:
        print(f"Caught input_temperature error: {error}\n")
    
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    print("Input data is '25'")
    try:
        result = input_temperature("25")
        print(f"Temperature is now {result}°C\n")

    except Exception as error:
        print(f"Caught input_temperature error: {error}\n")

    print("Input data is 'abc'")

    try:
        result = input_temperature("abc")

    except Exception as error:
        print(f"Caught input_temperature error: {error}\n")

    print("Input data is '100'")
    input_temperature("100")

    print("Input data is '-50'")
    input_temperature("-50")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()