import argparse
import pytest
from elevator import positive_int, floor_list, calc_travel_time

# Calculate travel time

def test_given_inputs():
  assert calc_travel_time([2, 9, 1, 32], 12, 10) == 560

def test_going_down_is_not_negative():
    assert calc_travel_time([1], 10, 1) == 9

def test_same_floor_costs_nothing():
    assert calc_travel_time([5, 5], 5, 3) == 0

def test_single_floor():
    assert calc_travel_time([4], 1, 2) == 6

## Positive integer

def test_positive_int_valid():
    assert positive_int("12") == 12

@pytest.mark.parametrize("bad", ["0", "-3", "abc", "", "2.5"])
def test_positive_int_rejects(bad):
    with pytest.raises(argparse.ArgumentTypeError):
        positive_int(bad)

# Floor list

def test_floor_list_valid():
    assert floor_list("7, 2,12") == [7, 2, 12]

@pytest.mark.parametrize("bad", ["", "3,,5", "3,5,", "3,a", "3,0", "3,-1"])
def test_floor_list_rejects(bad):
    with pytest.raises(argparse.ArgumentTypeError):
        floor_list(bad)