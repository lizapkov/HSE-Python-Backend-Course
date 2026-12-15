from typing import Optional

def operation(a: int, b: int) -> int:
    if (a == None) or (b == None):
        return None
    return a + b

def multiply(a: int, b: int) -> int:
    return a * b

def divide(a: float, b: float) -> Optional[float]:
    if b == 0:
        return None
    return a/b
