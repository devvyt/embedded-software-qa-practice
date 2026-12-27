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
    "num_and_text_float": (
        "1.0a",
        "f1.0",
    ),
    "num_and_text_int": (
        "1a",
        "f1",
    ),
    "bad_float": (
        "1.2.3",
        "--1.0",
        "+1.0",
        "1.0 ",
        " 1.0",
        ".1",
        "1 .0",
        "1,0",
    ),
    "bad_int": (
        0.0,
        0.5,
        1.0,
        "--1",
        "+1",
        " 1",
        "1 ",
        "0 1",
        "1,0",
        "1e0",
    ),
    "non_finite": (
        float("nan"),
        float("inf"),
        float("-inf"),
    ),
    "bool": (True, False),
}

MALFORMED_VALUES_FLOAT = (
    *_MALFORMED_VALUES_GROUPS["empty"],
    *_MALFORMED_VALUES_GROUPS["text"],
    *_MALFORMED_VALUES_GROUPS["num_and_text_float"],
    *_MALFORMED_VALUES_GROUPS["bad_float"],
    *_MALFORMED_VALUES_GROUPS["non_finite"],
    *_MALFORMED_VALUES_GROUPS["bool"],
)

MALFORMED_VALUES_INT = (
    *_MALFORMED_VALUES_GROUPS["empty"],
    *_MALFORMED_VALUES_GROUPS["text"],
    *_MALFORMED_VALUES_GROUPS["num_and_text_int"],
    *_MALFORMED_VALUES_GROUPS["bad_int"],
    *_MALFORMED_VALUES_GROUPS["non_finite"],
    *_MALFORMED_VALUES_GROUPS["bool"],
)
