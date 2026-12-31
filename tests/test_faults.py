from core.pneumatic_system import PneumaticSystem
from core.faults import FaultManager


def test_apply_pressure_drop():
    system = PneumaticSystem()
    faults = FaultManager(system)

    faults.apply_pressure_drop(0.3)

    assert system.supply_pressure == 0.3
    assert faults.get_state()["pressure_drop"]["active"] is True


def test_clear_pressure_drop():
    system = PneumaticSystem()
    faults = FaultManager(system)

    faults.apply_pressure_drop(0.3)
    faults.clear_pressure_drop()

    assert system.supply_pressure == 0.5
    assert faults.get_state()["pressure_drop"]["active"] is False