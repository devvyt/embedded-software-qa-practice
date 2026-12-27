import pytest
from shared_values import MALFORMED_VALUES_INT


@pytest.mark.parametrize(
    "initial_state, target_state",
    [
        (0, 0),
        (0, 1),
        (1, 0),
        (1, 1),
    ],
)
def test_output_enabled_valid_values(device_one, initial_state, target_state):
    device_one.set_output_enabled(initial_state)

    assert device_one.set_output_enabled(target_state) == "OK"
    assert device_one.get_output_enabled() == target_state


@pytest.mark.parametrize(
    "value",
    [
        -100,
        -1,
        2,
        100,
    ],
)
def test_output_enabled_out_of_range_values(device_one, value):
    device_one.set_output_enabled(1)

    assert device_one.set_output_enabled(value) == "ERROR"
    assert device_one.get_output_enabled() == 1


@pytest.mark.parametrize("value", MALFORMED_VALUES_INT)
def test_output_enabled_malformed_values(device_one, value):
    device_one.set_output_enabled(1)

    assert device_one.set_output_enabled(value) == "ERROR"
    assert device_one.get_output_enabled() == 1
