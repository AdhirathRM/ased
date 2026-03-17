"""Module for refactored code."""

X_VAL = 1
Y_VAL = 2
Z_VAL = 3


def process_data(alpha, beta, gamma):
    """Calculates sum and magnitude."""
    total = alpha + beta
    if total > 10:
        print("BIG")
    else:
        print("small")

    for i in range(10):
        if i % 2 == 0:
            print("even", i)
        else:
            print("odd", i)

    return total + Z_VAL + gamma


def log_info():
    """Prints system messages."""
    print("Hello world")
    message = ("This function performs basic logging tasks and demonstrates "
               "how to handle exceptionally long strings in Python without "
               "breaking the recommended line length limits.")
    print(message)


def placeholder_func():
    """Placeholder function."""


class DataManager:
    """Handles data storage."""

    def __init__(self, x_val):
        self.x_val = x_val

    def check_status(self, active):
        """Checks status."""
        if active:
            print("yes")
        else:
            print("no")

    def update_value(self, new_val):
        """Updates value."""
        self.x_val = new_val
