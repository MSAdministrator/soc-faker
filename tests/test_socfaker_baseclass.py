import json

from socfaker.baseclass import BaseClass


def test_repr_str_dict_of_a_generator_with_methods_do_not_recurse(socfaker_fixture):
    # network exposes a method (get_cidr_range); repr of a bound method used to
    # re-repr the instance and recurse forever.
    net = socfaker_fixture.network
    assert isinstance(repr(net), str)
    assert isinstance(str(net), str)
    assert json.loads(json.dumps(dict(net)))  # dict() is JSON-serializable


def test_methods_are_excluded_from_the_data_dict(socfaker_fixture):
    assert "get_cidr_range" not in dict(socfaker_fixture.network)


def test_nested_generator_objects_expand_to_plain_dicts():
    # A generator whose property returns another generator expands to nested
    # dicts, keeping dict()/json serialization working.
    class Inner(BaseClass):
        @property
        def value(self) -> str:
            return "x"

    class Outer(BaseClass):
        @property
        def inner(self) -> Inner:
            return Inner()

    data = dict(Outer())
    assert data == {"inner": {"value": "x"}}
    json.dumps(data)  # fully serializable


def test_a_reference_cycle_renders_as_a_placeholder_instead_of_recursing():
    class Looping(BaseClass):
        @property
        def me(self) -> "Looping":
            return self

    obj = Looping()
    # id(self) is seeded, so the self-reference renders as a placeholder.
    assert dict(obj) == {"me": "<Looping>"}
    assert isinstance(repr(obj), str)
