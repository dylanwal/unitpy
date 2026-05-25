
import pytest

import unitpy


def test_unit_define_abbr():
    u = unitpy.Unit("m")
    assert u.abbr == "m"


def test_unit_define_word():
    u = unitpy.Unit("meter")
    assert u.label == "meter"


def test_unit_define_abbr_short():
    u = unitpy.Unit.m
    assert u.abbr == "m"


def test_unit_define_word_short():
    u = unitpy.Unit.meter
    assert u.label == "meter"


def test_unit_define_abbr2():
    u = unitpy.Unit("W")
    assert u.abbr == "W"


def test_unit_define_word2():
    u = unitpy.Unit("watt")
    assert u.label == "watt"


def test_unit_define_abbr_short2():
    u = unitpy.Unit.W
    assert u.abbr == "W"


def test_unit_define_word_short2():
    u = unitpy.Unit.watt
    assert u.label == "watt"


def test_unit_copy():
    import copy
    a = unitpy.U.meter
    b = copy.copy(a)
    a *= unitpy.U.meter
    assert b.label == "meter"
    assert b != a


def test_unit_deepcopy():
    import copy
    a = unitpy.U.meter
    b = copy.deepcopy(a)
    a *= unitpy.U.meter
    assert b.label == "meter"
    assert b != a


def test_unit_prefix():
    u = unitpy.Unit("mm")
    assert u.abbr == "mm"
    assert u.multiplier == 0.001


def test_unit_prefix2():
    u = unitpy.Unit("kPa")
    assert u.abbr == "kPa"
    assert u.multiplier == 1000


@pytest.mark.parametrize("micro_symbol", ["µ", "μ", "𝜇", "𝝁"])
def test_unit_micro_prefix_symbols(micro_symbol):
    u = unitpy.Unit(f"{micro_symbol}m")
    assert u == unitpy.Unit("um")
    assert u.multiplier == 1e-6
