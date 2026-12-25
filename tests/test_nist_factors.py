"""
Compare the units with the factors that NIST prints.

The factors were read from NIST Special Publication 811 (2008), Appendix B.8, by a program, and not
copied from unit_NIST.py. NIST rounds a factor to seven digits, so a difference below 5e-7 is rounding.
https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication811e2008.pdf

Not in the list: Rankine (issue #15), the units that NIST prints with fewer digits, and electronvolt and
ton_liquid, which were not compared.
"""
import pytest

import unitpy

factors = {
    "meter": {
        "angstrom": 1.0e-10, "ua": 1.495979e11, "chain": 2.011684e1, "fathom": 1.828804,
        "foot": 3.048e-1, "foot_survey": 3.048006e-1, "inch": 2.54e-2, "micron": 1.0e-6,
        "mil": 2.54e-5, "mile": 1.609344e3, "mile_nautical": 1.852e3, "mile_survey": 1.609347e3,
        "parsec": 3.085678e16, "pica_computer": 4.233333e-3, "pica_printer": 4.217518e-3,
        "point_computer": 3.527778e-4, "point_printer": 3.514598e-4, "rod": 5.029210,
        "yard": 9.144e-1,
    },
    "meter**2": {
        "acre": 4.046873e3, "are": 1.0e2, "barn": 1.0e-28, "circular_mil": 5.067075e-10,
        "hectare": 1.0e4,
    },
    "meter**3": {
        "acre_foot": 1.233489e3, "barrel": 1.589873e-1, "bushel": 3.523907e-2, "cord": 3.624556,
        "cup": 2.365882e-4, "ounce_fluid_UK": 2.841306e-5, "ounce_fluid": 2.957353e-5,
        "gallon_UK": 4.54609e-3, "gallon": 3.785412e-3, "gill_UK": 1.420653e-4, "gill": 1.182941e-4,
        "liter": 1.0e-3, "peck": 8.809768e-3, "pint_dry": 5.506105e-4, "pint": 4.731765e-4,
        "quart_dry": 1.101221e-3, "quart": 9.463529e-4, "stere": 1.0, "tablespoon": 1.478676e-5,
        "teaspoon": 4.928922e-6,
    },
    "kilogram": {
        "carat": 2.0e-4, "grain": 6.479891e-5, "hundredweight_long": 5.080235e1,
        "hundredweight_short": 4.535924e1, "ounce": 2.834952e-2, "ounce_troy": 3.110348e-2,
        "pennyweight": 1.555174e-3, "pound": 4.535924e-1, "pound_troy": 3.732417e-1,
        "ton_assay": 2.916667e-2, "ton_long": 1.016047e3, "ton": 1.0e3, "ton_short": 9.071847e2,
    },
    "kilogram/meter": {
        "denier": 1.111111e-7, "tex": 1.0e-6,
    },
    "newton": {
        "dyne": 1.0e-5, "kip": 4.448222e3, "ounce_force": 2.780139e-1, "pound_force": 4.448222,
        "poundal": 1.382550e-1, "ton_force": 8.896443e3,
    },
    "pascal": {
        "atmosphere": 1.01325e5, "bar": 1.0e5, "centimeter_mercury": 1.333224e3,
        "centimeter_water": 9.80665e1, "foot_mercury": 4.063666e4, "foot_water": 2.989067e3,
        "inch_mercury": 3.386389e3, "inch_water": 2.490889e2, "millimeter_Hg": 1.333224e2,
        "psi": 6.894757e3, "torr": 1.333224e2,
    },
    "joule": {
        "british_thermal_unit_IT": 1.055056e3, "british_thermal_unit_th": 1.054350e3,
        "calorie_IT": 4.1868, "calorie_th": 4.184, "erg": 1.0e-7, "foot_poundal": 4.214011e-2,
        "quad": 1.055056e18, "therm_EC": 1.05506e8, "therm_US": 1.054804e8, "ton_TNT": 4.184e9,
    },
    "watt": {
        "horsepower_english": 7.456999e2, "horsepower": 7.46e2, "horsepower_metric": 7.354988e2,
    },
    "second": {
        "day": 8.64e4, "day_sidereal": 8.616409e4, "hour": 3.6e3, "hour_sidereal": 3.590170e3,
        "minute": 6.0e1, "minute_sidereal": 5.983617e1, "shake": 1.0e-8, "year": 3.1536e7,
        "year_sidereal": 3.155815e7, "year_tropical": 3.155693e7,
    },
    "radian": {
        "arcminute": 2.908882e-4, "arcsecond": 4.848137e-6, "degree": 1.745329e-2,
        "grade": 1.570796e-2, "angle_mil": 9.817477e-4, "revolution": 6.283185,
    },
    "meter/second": {
        "mph": 4.4704e-1,
    },
    "meter/second**2": {
        "standard_gravity": 9.80665, "galileo": 1.0e-2,
    },
    "pascal*second": {
        "poise": 1.0e-1,
    },
    "meter**2/second": {
        "stokes": 1.0e-4,
    },
    "lux": {
        "footcandle": 1.076391e1, "phot": 1.0e4,
    },
    "candela/meter**2": {
        "footlambert": 3.426259, "lambert": 3.183099e3, "stilb": 1.0e4,
    },
    "coulomb*meter": {
        "debye": 3.335641e-30,
    },
}
cases = [(unit, factor, si) for si, units in factors.items() for unit, factor in units.items()]


@pytest.mark.parametrize("unit, factor, si", cases)
def test_factor_is_the_one_nist_prints(unit, factor, si):
    value = (1 * unitpy.U(unit)).to(si).value
    assert value == pytest.approx(factor, rel=5e-7, abs=0)


def test_year_leap():
    # Not in NIST's table: 366 days.
    assert (1 * unitpy.U("year_leap")).to("day").value == pytest.approx(366)
