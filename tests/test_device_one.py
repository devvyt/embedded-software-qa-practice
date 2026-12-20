import pytest


FACTORY_DEFAULTS = {
    "frequency": 100.0,
    "amplitude": 1.0,
    "offset": 0.0,
    "output_enabled": 0,
    "waveform": 0,
}


def test_idn(device_one):
    idn = device_one.get_idn()
    assert idn == "LSG Serial #1234"


def test_calibration(device_one):
    cal = device_one.calibrate()
    assert cal == "OK"


def test_factory_reset(device_one):
    device_one.set_frequency(50.0)
    device_one.set_amplitude(5.0)
    device_one.set_offset(5.0)
    device_one.set_output_enabled(1)
    device_one.set_waveform(2)

    device_one.reset()

    actual = {
        "frequency": device_one.get_frequency(),
        "amplitude": device_one.get_amplitude(),
        "offset": device_one.get_offset(),
        "output_enabled": device_one.get_output_enabled(),
        "waveform": device_one.get_waveform(),
    }

    assert actual == pytest.approx(FACTORY_DEFAULTS)


SINGLE_DIGIT_BUG = pytest.mark.xfail(
    strict=True,
    reason=(
        "stringparser rejects single-digit ints for '{:.2f}' format "
        "(https://github.com/hgrecco/stringparser/issues/6)"
    ),
)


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
    [
        " ",
        "",
        None,
        "abc",
        "~!@#_",
        "5.0a",
        "f100.0",
        "1.2.3",
        "--50.0",
        "+50.0",
        ".5",
        "5 0.0",
        "a" * 1000,
        float("nan"),
        float("inf"),
        float("-inf"),
        True,
    ],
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
