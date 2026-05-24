import unittest
from src.calculator.cli import main

class TestCalculatorCLI(unittest.TestCase):
    def test_main(self):
        # This is a placeholder for testing the CLI main function.
        # You can implement tests that simulate user input and check output.
        self.assertIsNone(main())  # Assuming main() does not return anything

if __name__ == "__main__":
    unittest.main()