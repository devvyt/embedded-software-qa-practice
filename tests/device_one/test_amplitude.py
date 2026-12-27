import pytest
from shared_values import SINGLE_DIGIT_BUG, MALFORMED_VALUES_FLOAT


@pytest.mark.parametrize(
    "value",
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
def test_amplitude_valid_values(device_one, value):
    assert device_one.set_amplitude(value) == "OK"
    assert device_one.get_amplitude() == pytest.approx(value, rel=0, abs=1e-9)


@pytest.mark.parametrize(
    "value, expected_rounded_value",
    [
        (0.001, 0.0),
        (5.125, 5.12),
        (5.126, 5.13),
        (5.375, 5.38),
        (9.999, 10.0),
    ],
)
def test_amplitude_rounding_and_precision(device_one, value, expected_rounded_value):
    assert device_one.set_amplitude(value) == "OK"
    assert device_one.get_amplitude() == pytest.approx(
        expected_rounded_value, rel=0, abs=1e-9
    )


@pytest.mark.parametrize(
    "value",
    [
        -1.0,
        -0.01,
        -0.001,
        10.001,
        10.01,
        100.0,
    ],
)
def test_amplitude_out_of_range_values(device_one, value):
    device_one.set_amplitude(5.0)

    assert device_one.set_amplitude(value) == "ERROR"
    assert device_one.get_amplitude() == pytest.approx(5.0)


@pytest.mark.parametrize("value", MALFORMED_VALUES_FLOAT)
def test_amplitude_malformed_values(device_one, value):
    device_one.set_amplitude(5.0)

    assert device_one.set_amplitude(value) == "ERROR"
    assert device_one.get_amplitude() == pytest.approx(5.0)


@pytest.mark.parametrize(
    "value",
    [
        "5e0",
        1e-5,
    ],
)
def test_amplitude_rejects_scientific_notation(device_one, value):
    device_one.set_amplitude(5.0)

    assert device_one.set_amplitude(value) == "ERROR"
    assert device_one.get_amplitude() == pytest.approx(5.0)
