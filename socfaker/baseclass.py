"""Base class providing shared reflection and data helpers for soc-faker."""

from __future__ import annotations

import random
import uuid
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Iterator

# Guards against pathological nesting when serializing the object graph.
_MAX_DEPTH = 25


class BaseClass:
    """Base class exposing random/uuid helpers and dict-like reflection.

    ``dict(obj)``, ``str(obj)`` and ``repr(obj)`` render the generator's public
    data. Nested generator objects are expanded into plain dicts (so the result
    is JSON-serializable), callables are skipped, and cycles or excessive depth
    render as ``"<ClassName>"`` rather than recursing forever.
    """

    random = random

    def __init__(self) -> None:
        """Initialize the base class with a uuid helper."""
        self.uuid = uuid

    def _public_names(self, *, properties_only: bool) -> list[str]:
        """Names of the public data attributes to expose, callables excluded."""
        names = []
        for item in dir(self):
            if item.startswith("_") or item in self.__dict__ or item.startswith(("random", "uuid")):
                continue
            attr = getattr(type(self), item, None)
            if properties_only and not isinstance(attr, property):
                continue
            if callable(attr):
                # Skip methods: repr() of a bound method re-reprs the instance,
                # which would recurse, and a method is not output data anyway.
                continue
            names.append(item)
        return names

    def _as_dict(self, *, properties_only: bool = False) -> dict[str, Any]:
        """A JSON-serializable dict of this object's public data, expanding nested generators."""
        return {
            name: _serialize(getattr(self, name), {id(self)}, 1, properties_only=properties_only)
            for name in self._public_names(properties_only=properties_only)
        }

    def __str__(self) -> str:
        """Return a string of the object's public property values."""
        return str(self._as_dict(properties_only=True))

    def __repr__(self) -> str:
        """Return a string of the object's public data attributes."""
        return str(self._as_dict())

    def __iter__(self) -> Iterator[tuple[str, Any]]:
        """Iterate over the object's public data attributes as key/value pairs."""
        return iter(self._as_dict().items())

    def _get_data(self, file_path: str) -> list[str]:
        return_list: list[str] = []
        with open(file_path) as filehandle:
            for item in filehandle.readlines():
                return_list.append(item)
        return return_list


def _serialize(value: Any, seen: set[int], depth: int, *, properties_only: bool) -> Any:
    """Recursively convert a value to plain data, guarding against cycles and depth."""
    if depth > _MAX_DEPTH:
        return "<max-depth>"
    if isinstance(value, BaseClass):
        if id(value) in seen:
            return f"<{type(value).__name__}>"
        seen = seen | {id(value)}
        return {
            name: _serialize(getattr(value, name), seen, depth + 1, properties_only=properties_only)
            for name in value._public_names(properties_only=properties_only)
        }
    if isinstance(value, dict):
        if id(value) in seen:
            return "<cycle>"
        seen = seen | {id(value)}
        return {k: _serialize(v, seen, depth + 1, properties_only=properties_only) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        if id(value) in seen:
            return "<cycle>"
        seen = seen | {id(value)}
        return [_serialize(v, seen, depth + 1, properties_only=properties_only) for v in value]
    return value
