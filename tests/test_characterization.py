"""Characterization tests: lock the shape of every generator's output.

The rest of the suite only checks that a generator returns something. These
tests pin the *structure* -- the set of keys each generator produces and the
type of each value, two levels deep -- so a refactor that drops a field,
renames one, or changes a type is caught even though the values themselves are
random. The expected structure lives in ``characterization.json`` next to this
file; regenerate it deliberately with ``RECORD=1`` only when an output change is
intended.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pytest

from socfaker.baseclass import BaseClass

SNAPSHOT = Path(__file__).parent / "characterization.json"
# Recording samples generously so the snapshot captures the full union of
# random leaf types; verifying samples cheaply and checks that the current
# types are a subset, which keeps CI fast without flaking.
RECORD_ITERATIONS = 24
VERIFY_ITERATIONS = 4
# Expand one level: a generator's own property names are a stable schema, but
# nested dicts are often keyed by random data (e.g. network.port), so they are
# collapsed to "dict" rather than mined for keys.
MAX_DEPTH = 1


def _structure(value: Any, depth: int) -> Any:
    """A type/key fingerprint of a value, expanding generators and dicts to MAX_DEPTH."""
    if isinstance(value, BaseClass):
        if depth >= MAX_DEPTH:
            return "<object>"
        return _structure(dict(value), depth)
    if isinstance(value, dict):
        if depth >= MAX_DEPTH:
            return "dict"
        return {str(k): _structure(v, depth + 1) for k, v in sorted(value.items(), key=lambda kv: str(kv[0]))}
    if isinstance(value, (list, tuple)):
        return "list"
    if isinstance(value, bool):
        return "bool"
    return type(value).__name__


def _merge(a: Any, b: Any) -> Any:
    """Union two fingerprints so optional/random keys and mixed types are captured."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(a)
        for k, v in b.items():
            out[k] = _merge(out[k], v) if k in out else v
        return out
    if a == b:
        return a
    parts = sorted(set(str(a).split("|")) | set(str(b).split("|")))
    return "|".join(parts)


def _entry_objects() -> dict[str, Any]:
    """Every public generator entry point, keyed by a stable name."""
    from socfaker import SocFaker

    sf = SocFaker()
    entries: dict[str, Any] = {
        "agent": sf.agent,
        "alert": sf.alert,
        "application": sf.application,
        "computer": sf.computer,
        "container": sf.container,
        "dns": sf.dns,
        "email": sf.email,
        "employee": sf.employee,
        "file": sf.file,
        "http": sf.http,
        "location": sf.location,
        "network": sf.network,
        "operating_system": sf.operating_system,
        "organization": sf.organization,
        "process": sf.process,
        "registry": sf.registry,
        "words": sf.words,
        "products.azure.vm.details": sf.products.azure.vm.details,
        "products.azure.vm.metrics": sf.products.azure.vm.metrics,
        "products.elastic.document": sf.products.elastic.document,
        "products.servicenow.search": sf.products.servicenow.search(),
        "products.qualysguard.scan[0]": sf.products.qualysguard.scan()[0],
        "products.alienvault.usm": sf.products.alienvault.USM,
        "vulnerability": sf.vulnerability(),
    }
    return entries


def _fingerprint() -> dict[str, Any]:
    recording = os.environ.get("RECORD") == "1"
    iterations = RECORD_ITERATIONS if recording else VERIFY_ITERATIONS
    fp: dict[str, Any] = {}
    for _ in range(iterations):
        for name, obj in _entry_objects().items():
            structure = _structure(obj, 0)
            fp[name] = _merge(fp[name], structure) if name in fp else structure
    return fp


def _conforms(current: Any, expected: Any, path: str, problems: list[str]) -> None:
    """Current conforms to expected: same keys everywhere; leaf types a subset.

    Keys are generator property names, which are a fixed schema, so a dropped or
    renamed property is a mismatch. Leaf type strings may be a subset of the
    recorded union, which absorbs randomness (an optional ``None``, a value that
    is sometimes int and sometimes str) without being flaky.
    """
    if isinstance(expected, dict) or isinstance(current, dict):
        if not (isinstance(expected, dict) and isinstance(current, dict)):
            problems.append(f"{path}: shape changed ({type(current).__name__} vs recorded {type(expected).__name__})")
            return
        for key in sorted(set(expected) | set(current)):
            if key not in current:
                problems.append(f"{path}.{key}: property missing from output")
            elif key not in expected:
                problems.append(f"{path}.{key}: new property not in snapshot")
            else:
                _conforms(current[key], expected[key], f"{path}.{key}", problems)
        return
    cur_types = set(str(current).split("|"))
    exp_types = set(str(expected).split("|"))
    if not cur_types <= exp_types:
        problems.append(f"{path}: type {sorted(cur_types)} not within recorded {sorted(exp_types)}")


def test_public_api_structure_is_unchanged() -> None:
    current = _fingerprint()
    if os.environ.get("RECORD") == "1":
        SNAPSHOT.write_text(json.dumps(current, indent=2, sort_keys=True) + "\n")
        pytest.skip("recorded characterization snapshot")
    assert SNAPSHOT.exists(), f"{SNAPSHOT.name} is missing; recreate it deliberately with RECORD=1"
    expected = json.loads(SNAPSHOT.read_text())
    problems: list[str] = []
    for name in sorted(set(expected) | set(current)):
        if name not in current:
            problems.append(f"{name}: entry missing")
        elif name not in expected:
            problems.append(f"{name}: new entry not in snapshot")
        else:
            _conforms(current[name], expected[name], name, problems)
    assert not problems, "generator output structure changed:\n" + "\n".join(f"  - {p}" for p in problems)
