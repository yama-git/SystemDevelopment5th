"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_add_value_above_max(self):
        """Test that adding a value above 1,000,000 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = 1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_add_value_below_min(self):
        """Test that adding a value below -1,000,000 raises InvalidInputException."""
        # Arrange
        calc = Calculator()
        a = -1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_add_second_value_above_max(self):
        """Test that adding a second value above 1,000,000 raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(1, 1000001)

    def test_add_second_value_below_min(self):
        """Test that adding a second value below -1,000,000 raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(1, -1000001)

    def test_add_max_boundary_value(self):
        """Test that the exact max value 1,000,000 is accepted."""
        # Arrange
        calc = Calculator()
        expected = 1000000

        # Act
        result = calc.add(1000000, 0)

        # Assert
        assert result == expected

    def test_add_min_boundary_value(self):
        """Test that the exact min value -1,000,000 is accepted."""
        # Arrange
        calc = Calculator()
        expected = -1000000

        # Act
        result = calc.add(-1000000, 0)

        # Assert
        assert result == expected

class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_first_value_out_of_range(self):
        """Test that subtracting with first value out of range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(1000001, 1)

    def test_subtract_second_value_out_of_range(self):
        """Test that subtracting with second value out of range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(1, 1000001)

class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_first_value_out_of_range(self):
        """Test that multiplying with first value out of range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(1000001, 1)

    def test_multiply_second_value_out_of_range(self):
        """Test that multiplying with second value out of range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(1, 1000001)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        calc = Calculator()
        a = 6
        b = 3
        expected = 2

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_by_zero(self):
        """Test that dividing by zero raises ValueError."""
        # Arrange
        calc = Calculator()
        a = 6
        b = 0

        # Act & Assert
        with pytest.raises(ValueError):
            calc.divide(a, b)

    def test_divide_by_zero(self):
        """Test that dividing by zero raises ValueError."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(ValueError):
            calc.divide(6, 0)

    def test_divide_first_value_out_of_range(self):
        """Test that dividing with first value out of range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(1000001, 1)

    def test_divide_second_value_out_of_range(self):
        """Test that dividing with second value out of range raises InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(1, 1000001)
            



