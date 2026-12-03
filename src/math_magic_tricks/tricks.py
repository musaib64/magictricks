
def birth_year_trick(
    number: int,
    birth_year: int,
    target_year: int = 2026,
) -> int:
    """
    Perform a mathematical number trick.

    Example:
    Choose 14, use birth year 1998, and target year 2026.
    The result is 1428.
    """
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("number must be an integer")

    if not isinstance(birth_year, int) or isinstance(birth_year, bool):
        raise TypeError("birth_year must be an integer")

    if not isinstance(target_year, int) or isinstance(target_year, bool):
        raise TypeError("target_year must be an integer")

    result = (number * 2 + 5) * 50 + (target_year - 250) - birth_year

    return result
