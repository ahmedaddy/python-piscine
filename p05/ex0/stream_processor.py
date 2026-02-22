from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return (
            isinstance(data, list)
            and all(isinstance(x, (int, float)) for x in data)
        )

    def process(self, data: Any) -> str:
        try:
            if not self.validate(data):
                raise ValueError("Invalid data")
            sum_data = sum(data)
            length = len(data)
            return f"Processed {length} numeric values, sum={sum_data}, \
avg={sum_data / length:.1f}"
        except Exception as e:
            print("Numeric Processing Error:", e)
        return str(data)


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        try:
            if not self.validate(data):
                raise ValueError("Invalid data")
            words = len(data.split())
            length = len(data)
            return f"Processed text: {length} characters, {words} words"
        except Exception as e:
            print("Text Processing Error:", e)
        return data


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def process(self, data: Any) -> str:
        try:
            if not self.validate(data):
                raise ValueError("Invalid data")
            level, message = data.split(":", 1)
            level = level
            message = message.strip()
            bracket_message = ""
            if level == "ERROR":
                bracket_message = "ALERT"
            elif level == "INFO":
                bracket_message = "INFO"

            return f"[{bracket_message}] {level} level detected: {message}"
        except Exception as e:
            return f"Log processing error: {e}"

    def format_output(self, result: str) -> str:
        return result


if __name__ == "__main__":
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    numeric = NumericProcessor()
    numbers = [1, 2, 3, 4, 5]
    print(f"Processing data: {numbers}")
    print("Validation: Numeric data verified")
    print(numeric.format_output(numeric.process(numbers)))

    text = TextProcessor()
    print("\nInitializing Text Processor...")
    print('Processing data: "Hello Nexus World"')
    print("Validation: Text data verified")
    print(text.format_output(text.process("Hello Nexus World")))

    log = LogProcessor()
    print("\nInitializing Log Processor...")
    print("Processing data: \"ERROR: Connection timeout\"")
    print("Validation: Log entry verified")
    print(log.format_output(log.process("ERROR: Connection timeout")))

    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    data_samples = [numbers, "Hello Nexus World", "ERROR: Connection timeout"]
    processors = [
        NumericProcessor(),
        TextProcessor(),
        LogProcessor()
    ]
    i = 0
    for processor in processors:
        result = processor.process(data_samples[i])
        print(f"Result {i + 1}: {result}")
        i += 1
    print("\nFoundation systems online. Nexus ready for advanced streams.")
