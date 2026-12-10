# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Modernized the project to match current tooling: `pyproject.toml` with the
  hatchling build backend and [uv](https://docs.astral.sh/uv/) for dependency
  management, replacing `setup.py` and `requirements*.txt`.
- Python 3.11 or later is now required (was 3.7+).
- Dependencies updated to current releases: pendulum 3, `beautifulsoup4`
  (replacing the `bs4` shim), lxml 5, netaddr 1, plus `html5lib`; the stdlib
  `ipaddress` backport was dropped.
- Continuous integration runs ruff, mypy (strict) and pytest across Python
  3.11-3.13 on Linux, macOS and Windows in a single workflow, replacing the
  four per-OS workflows. Added pre-commit, a `Makefile` and `py.typed`.
- The codebase is now linted and formatted with ruff and fully type-annotated.

### Added

- Characterization tests (`tests/test_characterization.py`) that lock the output
  structure (keys and value types) of every public generator, deepening a suite
  that previously only checked that generators returned something.
- `Agent.ephemeral_id`, the correctly spelled property; the misspelled
  `ephermeral_id` is kept as a deprecated alias.

### Removed

- Dead Python-2 code: `Process.__search_dict` (unused, used `dict.iteritems()`)
  and the `BytesIO` import fallback in `pcap`.

### Fixed

- Flaky tests made deterministic: `OperatingSystem.name` no longer returns an
  empty string, AlienVault USM latitude/longitude assertions accept a valid
  `0.0`, and the characterization snapshot records only each generator's
  mandatory keys so random optional fields do not cause spurious failures.
- Windows: the Windows event-log generator split bundled file paths on `/`,
  which raised `IndexError` on backslash paths; it now uses `os.path.basename`.
- `repr()`, `str()` and `dict()` on a generator no longer recurse infinitely.
  `BaseClass` reflection included bound methods, and `repr()` of a bound method
  re-`repr()`s its instance, so any generator with a public method (e.g.
  `network`) overflowed the stack. Reflection now skips callables, expands
  nested generator objects into plain dicts (so `dict(obj)` is
  JSON-serializable), and guards against cycles and excessive depth.

## [2.1.0] - 2020-08-29

    - Minor bug fixes
    - Cleaned up stale code and print statements

## [2.0.1] - 2020-07-22

    - Minor bug fixes
    - Add ability to return json object on root object call

## [2.0.0] - 2020-07-21

    - Refactored and added documentation across all classes
    - Introduced a base class
    - Added the following classes of data which can be faked:
        - Agent
        - Alert
        - Cloud
        - Container
        - DNS
        - Elastic Documents & Fields
        - HTTP
        - Location
        - Operating System
        - PCAP
        - Process
        - Registry
        - Timestamp
        - Words
    - Expanded several other classes as well
    - Added tests for all available classes, properties, and methods
    - Updated and generated documentation for all properties and methods

## [1.0.0] - 2020-01-28

    - Initial release of soc-faker
