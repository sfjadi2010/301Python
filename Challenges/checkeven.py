"""Utility module for checking even numbers."""


class Utilities:
    """Utility class for number operations."""

    def __init__(self, num):
        """
        Initialize Utilities with a number.
        
        :param num: The number to check
        """
        self.num = num

    def is_even(self):
        """
        Check if the number is even.
        
        :return: True if the number is even, False otherwise
        """
        return self.num % 2 == 0