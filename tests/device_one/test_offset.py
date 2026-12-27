import pytest
from shared_values import SINGLE_DIGIT_BUG, ALL_MALFORMED_VALUES


@pytest.mark.parametrize(
    "offset",
    [
        pytest.param(0, marks=SINGLE_DIGIT_BUG),
        -0.0,
        0.0,
        0.01,
        5.0,
        9.99,
        10.0,
    ],
)
def test_offset_valid_values(device_one, offset):
    device_one.set_offset(1.0)

    assert device_one.set_offset(offset) == "OK"
    assert device_one.get_offset() == pytest.approx(offset, rel=0, abs=1e-9)


@pytest.mark.parametrize(
    "offset, expected_rounded_value",
    [
        (0.001, 0.0),
        (5.125, 5.12),
        (5.126, 5.13),
        (5.375, 5.38),
        (9.999, 10.0),
    ],
)
def test_offset_rounding_and_precision(device_one, offset, expected_rounded_value):
    device_one.set_offset(1.0)

    assert device_one.set_offset(offset) == "OK"
    assert device_one.get_offset() == pytest.approx(
        expected_rounded_value, rel=0, abs=1e-9
    )


@pytest.mark.parametrize(
    "offset",
    [
        -1.0,
        -0.01,
        -0.001,
        10.001,
        10.01,
        100.0,
    ],
)
def test_offset_out_of_range_values(device_one, offset):
    device_one.set_offset(5.0)

    assert device_one.set_offset(offset) == "ERROR"
    assert device_one.get_offset() == pytest.approx(5.0)


@pytest.mark.parametrize("offset", ALL_MALFORMED_VALUES)
def test_offset_malformed_values(device_one, offset):
    device_one.set_offset(5.0)

    assert device_one.set_offset(offset) == "ERROR"
    assert device_one.get_offset() == pytest.approx(5.0)


@pytest.mark.parametrize("offset", ["5e0", 1e-5])
def test_offset_rejects_scientific_notation(device_one, offset):
    device_one.set_offset(5.0)

    assert device_one.set_offset(offset) == "ERROR"
    assert device_one.get_offset() == pytest.approx(5.0)
