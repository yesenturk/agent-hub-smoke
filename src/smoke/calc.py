"""Küçük hesap modülü (smoke repo)."""


def add(a: int, b: int) -> int:
    return a + b


def mul(a: int, b: int) -> int:
    return a * b


def div(a: int, b: int) -> float:
    if b == 0:
        raise ValueError("Sıfıra bölünemez.")
    return a / b
