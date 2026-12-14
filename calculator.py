"""
Tiny demo module for the RootCause AI demo repository.

It is deliberately simple: the point is to break CI on purpose in
well-understood ways (see README.md, "Failure scenarios").
"""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def average(values: list[float]) -> float:
    if not values:
        raise ValueError("average() of empty list")
    return sum(values) / len(values)