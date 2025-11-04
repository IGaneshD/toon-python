# Copyright (c) 2025 TOON Format Organization
# SPDX-License-Identifier: MIT
"""Type definitions for TOON format.

Defines type aliases and TypedDict classes for JSON values, encoding/decoding
options, and internal types used throughout the package.
"""

from typing import Any, Dict, List, Literal, Optional, TypedDict, Union

# JSON-compatible types
JsonPrimitive = Union[str, int, float, bool, None]
JsonObject = Dict[str, Any]
JsonArray = List[Any]
JsonValue = Union[JsonPrimitive, JsonArray, JsonObject]

# Delimiter type
Delimiter = str
DelimiterKey = Literal["comma", "tab", "pipe"]


class EncodeOptions(TypedDict, total=False):
    """Options for TOON encoding.

    Attributes:
        indent: Number of spaces per indentation level for TOON input (default: 2)
        json_indent: Number of spaces for JSON output indentation (default: None)
        delimiter: Delimiter character for arrays (default: comma)
        lengthMarker: Optional marker to prefix array lengths (default: False)
    """

    indent: int
    delimiter: Delimiter
    lengthMarker: Union[Literal["#"], Literal[False]]


class ResolvedEncodeOptions:
    """Resolved encoding options with defaults applied."""

    def __init__(
        self,
        indent: int = 2,
        delimiter: str = ",",
        length_marker: Union[Literal["#"], Literal[False]] = False,
    ) -> None:
        self.indent = indent
        self.delimiter = delimiter
        self.lengthMarker: Union[str, Literal[False]] = length_marker


class DecodeOptions:
    """Options for TOON decoding.

    Attributes:
        indent: Number of spaces per indentation level for TOON input (default: 2)
        json_indent: Number of spaces for JSON output indentation (default: None)
        strict: Enable strict validation (default: True)
    """

    def __init__(self, indent: int = 2, strict: bool = True, json_indent: Optional[int] = None) -> None:
        self.indent = indent
        self.strict = strict
        self.json_indent = json_indent


# Depth type for tracking indentation level
Depth = int
