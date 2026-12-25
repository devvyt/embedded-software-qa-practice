import pytest
from shared_values import SINGLE_DIGIT_BUG, ALL_MALFORMED_VALUES


@pytest.mark.parametrize(
    "frequency",
    [
        pytest.param(1, marks=SINGLE_DIGIT_BUG),
        1.0,
        1.01,
        50_000.0,
        99_999.99,
        100_000.0,
    ],
)
def test_frequency_valid_values(device_one, frequency):
    assert device_one.set_frequency(frequency) == "OK"
    assert device_one.get_frequency() == pytest.approx(frequency, rel=0, abs=1e-9)


@pytest.mark.parametrize(
    "frequency, expected_rounded_value",
    [
        (50.125, 50.12),
        (50.126, 50.13),
        (50.375, 50.38),
        (1.001, 1.0),
        (99_999.999, 100_000.0),
    ],
)
def test_frequency_rounding_and_precision(
    device_one, frequency, expected_rounded_value
):
    assert device_one.set_frequency(frequency) == "OK"
    assert device_one.get_frequency() == pytest.approx(
        expected_rounded_value, rel=0, abs=1e-9
    )


@pytest.mark.parametrize(
    "frequency",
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
def test_frequency_out_of_range_values(device_one, frequency):
    device_one.set_frequency(50.0)

    assert device_one.set_frequency(frequency) == "FREQ_ERROR"
    assert device_one.get_frequency() == pytest.approx(50.0)


@pytest.mark.parametrize(
    "frequency",
    ALL_MALFORMED_VALUES,
)
def test_frequency_malformed_values(device_one, frequency):
    device_one.set_frequency(50.0)

    assert device_one.set_frequency(frequency) == "ERROR"
    assert device_one.get_frequency() == pytest.approx(50.0)


@pytest.mark.parametrize(
    "frequency",
    [
        "1e3",
        1e20,
    ],
)
def test_frequency_rejects_scientific_notation(device_one, frequency):
    device_one.set_frequency(50.0)

    assert device_one.set_frequency(frequency) == "ERROR"
    assert device_one.get_frequency() == pytest.approx(50.0)
