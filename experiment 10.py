"""
exceptions_demo.py
Shows try/except/finally, custom exceptions, re-raising, and best practices.
"""

class InvalidAgeError(ValueError):
    """Custom exception for demonstration"""
    pass

def safe_divide(a, b):
    """
    Demonstrates basic try/except and raising exceptions.
    Returns division result or None if invalid input.
    """
    try:
        return a / b
    except ZeroDivisionError as e:
        print("Caught ZeroDivisionError:", e)
        return None
    except TypeError as e:
        print("Caught TypeError (maybe non-numeric):", e)
        raise  # re-raise so caller can handle it if needed
    finally:
        # finally always runs, used for cleanup actions
        print("safe_divide: finished attempt")

def parse_age_and_check(age_value):
    """
    Demonstrates raising a custom exception when an invalid condition occurs.
    """
    try:
        age = int(age_value)
    except ValueError:
        raise ValueError(f"Age must be an integer, got {age_value!r}")

    if age < 0 or age > 150:
        # raise a custom exception with helpful message
        raise InvalidAgeError(f"Unrealistic age: {age}")

    return age

# Example usage
if __name__ == '__main__':
    print('Division examples:')
    print('10/2 =', safe_divide(10, 2))
    print('10/0 =', safe_divide(10, 0))
    try:
        print('10/"a" =>', safe_divide(10, "a"))
    except Exception as e:
        print('Re-caught exception at top-level:', type(e).__name__, e)

    print('\nAge parsing examples:')
    for val in ['25', '-5', 'abc', '200']:
        try:
            age = parse_age_and_check(val)
            print(f"Parsed age {age} OK")
        except InvalidAgeError as e:
            print('InvalidAgeError:', e)
        except ValueError as e:
            print('ValueError:', e)

