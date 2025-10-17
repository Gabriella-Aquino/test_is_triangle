import pytest
from main import is_triangle

def test_valid_triangle():
  assert is_triangle(5, 5, 5)
  assert is_triangle(3, 4, 5)

def test_all_sides_zero():
  result = is_triangle(0, 0, 0)
  assert result == False

def test_no_side_may_have_length_of_zero():
  result = is_triangle(7, 0, 10)
  assert result == False

def test_each_side_shorter_than_sum_all_sides_divided_by_2():
  result = is_triangle(8, 16, 32)
  assert result == False

def test_one_side_equals_sum_the_other():
  result = is_triangle(10, 10, 20)
  assert result == False