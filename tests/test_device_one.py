import pytest


FACTORY_DEFAULTS = {
    "frequency": 100.0,
    "amplitude": 1.0,
    "offset": 0.0,
    "output_enabled": 0,
    "waveform": 0
}


def test_idn_is_correct(device_one):
    idn = device_one.get_idn()
    assert idn == "LSG Serial #1234"


def test_calibration_ok(device_one):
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
        "waveform": device_one.get_waveform()
    }

    assert actual == pytest.approx(FACTORY_DEFAULTS)