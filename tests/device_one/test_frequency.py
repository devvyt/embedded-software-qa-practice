import pytest
from shared_values import SINGLE_DIGIT_BUG, MALFORMED_VALUES_FLOAT


@pytest.mark.parametrize(
    "value",
    [
        pytest.param(1, marks=SINGLE_DIGIT_BUG),
        1.0,
        1.01,
        50_000.0,
        99_999.99,
        100_000.0,
    ],
)
def test_frequency_valid_values(device_one, value):
    assert device_one.set_frequency(value) == "OK"
    assert device_one.get_frequency() == pytest.approx(value, rel=0, abs=1e-9)


@pytest.mark.parametrize(
    "value, expected_rounded_value",
    [
        (50.125, 50.12),
        (50.126, 50.13),
        (50.375, 50.38),
        (1.001, 1.0),
        (99_999.999, 100_000.0),
    ],
)
def test_frequency_rounding_and_precision(device_one, value, expected_rounded_value):
    assert device_one.set_frequency(value) == "OK"
    assert device_one.get_frequency() == pytest.approx(
        expected_rounded_value, rel=0, abs=1e-9
    )


@pytest.mark.parametrize(
    "value",
    [
        -1.0,
        -0.0,
        0.0,
        0.99,
        0.999,
        100_000.004,
        100_000.01,
        100_000_000.0,
    ],
)
def test_frequency_out_of_range_values(device_one, value):
    device_one.set_frequency(50.0)

    assert device_one.set_frequency(value) == "FREQ_ERROR"
    assert device_one.get_frequency() == pytest.approx(50.0)


@pytest.mark.parametrize(
    "value",
    MALFORMED_VALUES_FLOAT,
)
def test_frequency_malformed_values(device_one, value):
    device_one.set_frequency(50.0)

    assert device_one.set_frequency(value) == "ERROR"
    assert device_one.get_frequency() == pytest.approx(50.0)


@pytest.mark.parametrize(
    "value",
    [
        "1e3",
        1e20,
    ],
)
def test_frequency_rejects_scientific_notation(device_one, value):
    device_one.set_frequency(50.0)

    assert device_one.set_frequency(value) == "ERROR"
    assert device_one.get_frequency() == pytest.approx(50.0)
