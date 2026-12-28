import pytest
from shared_values import MALFORMED_VALUES_INT


@pytest.mark.parametrize(
    "initial_state, target_state",
    [
        (0, 0),
        (0, 1),
        (1, 1),
        (1, 2),
        (2, 2),
        (2, 3),
        (3, 3),
        (3, 0),
    ],
)
def test_waveform_valid_values(device_one, initial_state, target_state):
    device_one.set_waveform(initial_state)

    assert device_one.set_waveform(target_state) == "OK"
    assert device_one.get_waveform() == target_state


@pytest.mark.parametrize(
    "value",
    [
        -100,
        -1,
        4,
        100,
    ],
)
def test_waveform_out_of_range_values(device_one, value):
    device_one.set_waveform(1)

    assert device_one.set_waveform(value) == "ERROR"
    assert device_one.get_waveform() == 1


@pytest.mark.parametrize("value", MALFORMED_VALUES_INT)
def test_waveform_malformed_values(device_one, value):
    device_one.set_waveform(1)

    assert device_one.set_waveform(value) == "ERROR"
    assert device_one.get_waveform() == 1
