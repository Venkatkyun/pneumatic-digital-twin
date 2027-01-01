
from core.machine import PneumaticMachine


def test_apply_pressure_drop():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_pressure_drop(0.3)

    assert machine.pneumatic_system.supply_pressure == 0.3
    assert faults.get_state()["pressure_drop"]["active"] is True


def test_clear_pressure_drop():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_pressure_drop(0.3)
    faults.clear_pressure_drop()

    assert machine.pneumatic_system.supply_pressure == 0.5
    assert faults.get_state()["pressure_drop"]["active"] is False


def test_apply_air_leakage():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_air_leakage(0.05)

    assert machine.pneumatic_system.leakage_rate == 0.05
    assert faults.get_state()["air_leakage"]["active"] is True


def test_clear_air_leakage():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_air_leakage(0.05)
    faults.clear_air_leakage()

    assert machine.pneumatic_system.leakage_rate == 0.0
    assert machine.pneumatic_system.leakage_flow_lpm == 0.0
    assert faults.get_state()["air_leakage"]["active"] is False


def test_air_leakage_reduces_pressure():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_air_leakage(0.05)
    system = machine.pneumatic_system

    initial_pressure = system.supply_pressure
    system.update(1.0, [])

    assert system.supply_pressure < initial_pressure
    assert system.supply_pressure == 0.45


def test_air_leakage_increases_air_consumption():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_air_leakage(0.05)
    system = machine.pneumatic_system

    system.update(1.0, [])

    assert system.leakage_flow_lpm > 0
    assert system.total_air_consumed_liters > 0


def test_apply_actuator_slowdown():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    original_speed = machine.axis_x.extension_speed

    faults.apply_actuator_slowdown("x", 0.5)

    assert machine.axis_x.extension_speed == original_speed * 0.5
    assert faults.get_state()["actuator_slowdown"]["active"] is True


def test_clear_actuator_slowdown():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    original_speed = machine.axis_x.extension_speed

    faults.apply_actuator_slowdown("x", 0.5)
    faults.clear_actuator_slowdown()

    assert machine.axis_x.extension_speed == original_speed
    assert faults.get_state()["actuator_slowdown"]["active"] is False


def test_actuator_slowdown_both_axes():
    machine = PneumaticMachine()
    faults = machine.fault_manager

    faults.apply_actuator_slowdown("both", 0.5)

    assert machine.axis_x.extension_speed == 0.125
    assert machine.axis_z.extension_speed == 0.1


# from core.pneumatic_system import PneumaticSystem
# from core.faults import FaultManager
# from core.machine import PneumaticMachine


# def test_apply_pressure_drop():
#     system = PneumaticSystem()
#     faults = FaultManager(system)

#     faults.apply_pressure_drop(0.3)

#     assert system.supply_pressure == 0.3
#     assert faults.get_state()["pressure_drop"]["active"] is True


# def test_clear_pressure_drop():
#     system = PneumaticSystem()
#     faults = FaultManager(system)

#     faults.apply_pressure_drop(0.3)
#     faults.clear_pressure_drop()

#     assert system.supply_pressure == 0.5
#     assert faults.get_state()["pressure_drop"]["active"] is False

# def test_apply_air_leakage():
#     system = PneumaticSystem()
#     faults = FaultManager(system)

#     faults.apply_air_leakage(0.05)

#     assert system.leakage_rate == 0.05
#     assert faults.get_state()["air_leakage"]["active"] is True


# def test_clear_air_leakage():
#     system = PneumaticSystem()
#     faults = FaultManager(system)

#     faults.apply_air_leakage(0.05)
#     faults.clear_air_leakage()

#     assert system.leakage_rate == 0.0
#     assert system.leakage_flow_lpm == 0.0
#     assert faults.get_state()["air_leakage"]["active"] is False


# def test_air_leakage_reduces_pressure():
#     system = PneumaticSystem()
#     faults = FaultManager(system)

#     faults.apply_air_leakage(0.05)
#     initial_pressure = system.supply_pressure

#     system.update(1.0, [])

#     assert system.supply_pressure < initial_pressure
#     assert system.supply_pressure == 0.45


# def test_air_leakage_increases_air_consumption():
#     system = PneumaticSystem()
#     faults = FaultManager(system)

#     faults.apply_air_leakage(0.05)
#     system.update(1.0, [])

#     assert system.leakage_flow_lpm > 0
#     assert system.total_air_consumed_liters > 0

# # from core.machine import PneumaticMachine


# def test_apply_actuator_slowdown():
#     machine = PneumaticMachine()
#     faults = machine.fault_manager

#     original_speed = machine.axis_x.extension_speed

#     faults.apply_actuator_slowdown("x", 0.5)

#     assert machine.axis_x.extension_speed == original_speed * 0.5
#     assert faults.get_state()["actuator_slowdown"]["active"] is True


# def test_clear_actuator_slowdown():
#     machine = PneumaticMachine()
#     faults = machine.fault_manager

#     original_speed = machine.axis_x.extension_speed

#     faults.apply_actuator_slowdown("x", 0.5)
#     faults.clear_actuator_slowdown()

#     assert machine.axis_x.extension_speed == original_speed
#     assert faults.get_state()["actuator_slowdown"]["active"] is False


# def test_actuator_slowdown_both_axes():
#     machine = PneumaticMachine()
#     faults = machine.fault_manager

#     faults.apply_actuator_slowdown("both", 0.5)

#     assert machine.axis_x.extension_speed == 0.125
#     assert machine.axis_z.extension_speed == 0.1

