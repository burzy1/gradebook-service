import os

PASS_MARK = 50


def letter(percentage: float) -> str:
    """Grade a percentage from 0 to 100, returning A, B, C or F."""
    if percentage >= 80:
        return "A"
    if percentage >= 65:
        return "B"
    if percentage >= PASS_MARK:
        return "C"
    return "F"

def passed(percentage: float) -> bool:
    """Return A, B, C or F for a percentage."""
    return percentage >= PASS_MARK

def add_bonus(percentage: float, bonus: float) -> float:
    """Add bonus points to percentage, capping the result at 100."""
    return min(percentage + bonus, 100)