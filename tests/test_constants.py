import pytest


from orbit_sim.constants import MU_EARTH, R_EARTH

def test_constants():
    assert pytest.approx(MU_EARTH*1000/R_EARTH**2, abs=0.01) == 9.798  # Check that the gravitational acceleration at Earth's surface is approximately 9.798 m/s^2