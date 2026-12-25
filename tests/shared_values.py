import pytest


SINGLE_DIGIT_BUG = pytest.mark.xfail(
    strict=True,
    reason=(
        "stringparser rejects single-digit ints for '{:.2f}' format "
        "(https://github.com/hgrecco/stringparser/issues/6)"
    ),
)

FACTORY_DEFAULTS = {
    "frequency": 100.0,
    "amplitude": 1.0,
    "offset": 0.0,
    "output_enabled": 0,
    "waveform": 0,
}

_MALFORMED_VALUES_GROUPS = {
    "empty": (
        " ",
        "",
        None,
    ),
    "text": (
        "abc",
        "~!@#_",
        pytest.param("a" * 1000, id="long_text_1000"),
    ),
    "num_and_text": (
        "1.0a",
        "f1.0",
    ),
    "bad_num": (
        "1.2.3",
        "--1.0",
        "+1.0",
        ".1",
        "1 .0",
        "1,0",
    ),
    "non_finite": (
        float("nan"),
        float("inf"),
        float("-inf"),
    ),
    "bool": (True, False),
}

ALL_MALFORMED_VALUES = tuple(
    val for group in _MALFORMED_VALUES_GROUPS.values() for val in group
)
