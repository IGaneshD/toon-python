# Copyright (c) 2025 TOON Format Organization
# SPDX-License-Identifier: MIT
"""TOON Format for Python.

Token-Oriented Object Notation (TOON) is a compact, human-readable serialization
format optimized for LLM contexts. Achieves 30-60% token reduction vs JSON while
maintaining readability and structure.

This package provides encoding and decoding functionality with 100% compatibility
with the official TOON specification (v1.3).

Example:
    >>> from toon_format import encode, decode
    >>> data = {"name": "Alice", "age": 30}
    >>> toon = encode(data)
    >>> print(toon)
    name: Alice
    age: 30
    >>> decode(toon)
    {'name': 'Alice', 'age': 30}
"""

from typing import Optional, Union
import json

from .decoder import ToonDecodeError, decode as _decode
from .encoder import encode
from .types import DecodeOptions, Delimiter, DelimiterKey, EncodeOptions, JsonValue
from .utils import compare_formats, count_tokens, estimate_savings

__version__ = "0.1.1"

__all__ = [
    "encode",
    "decode",
    "ToonDecodeError",
    "Delimiter",
    "DelimiterKey",
    "EncodeOptions",
    "DecodeOptions",
    "count_tokens",
    "estimate_savings",
    "compare_formats",
]


def decode(
    input_str: str,
    options: Optional[DecodeOptions] = None,
    json_indent: Optional[int] = None,
) -> Union[JsonValue, str]:
    """Decode a TOON-formatted string to a Python value or a JSON string.

    Args:
        input_str: TOON-formatted string
        options: Optional decoding options
        json_indent: Number of spaces for JSON output indentation. If set, the
            result is a JSON string, otherwise it's a Python value.

    Returns:
        Decoded Python value (if `json_indent` is None) or a JSON string (if
        `json_indent` is set).

    Raises:
        ToonDecodeError: If input is malformed
    """
    if options is None:
        options = DecodeOptions()

    if json_indent is not None:
        options.json_indent = json_indent

    # The actual decoding logic is in the internal decoder
    return _decode(input_str, options)
