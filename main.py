"""Demo utility for basic math and string operations."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


# TODO: implement a divide function that handles division by zero
# def divide(a, b):
#     ...


def reverse_string(s):
    return s[::-1]


if __name__ == "__main__":
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"subtract(5, 2) = {subtract(5, 2)}")
    print(f"multiply(4, 3) = {multiply(4, 3)}")
    print(f"reverse_string('hello') = {reverse_string('hello')}")
