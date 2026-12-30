
import pytest

from core.cylinder import PneumaticCylinder
from core.pneumatic_system import PneumaticSystem


def create_cylinder():

    return PneumaticCylinder(
        name="Axis X",
        bore_mm=25,
        rod_mm=10,
        stroke_mm=200,
        extension_speed=0.25,
        retraction_speed=0.30
    )


def test_extension_force():

    system = PneumaticSystem()

    force = system.extension_force(25)

    assert force == pytest.approx(245.44, abs=0.1)


def test_retraction_force():

    system = PneumaticSystem()

    force = system.retraction_force(25, 10)

    assert force == pytest.approx(206.17, abs=0.1)


def test_air_consumption():

    system = PneumaticSystem()

    consumption = system.air_consumption_per_cycle(
        bore_mm=25,
        rod_mm=10,
        stroke_mm=200
    )

    assert consumption > 0


def test_no_flow_when_stopped():

    system = PneumaticSystem()

    cylinder = create_cylinder()

    flow = system.calculate_flow_rate([cylinder])

    assert flow == 0


def test_flow_during_extension():

    system = PneumaticSystem()

    cylinder = create_cylinder()
    cylinder.extend()

    flow = system.calculate_flow_rate([cylinder])

    assert flow > 0


def test_air_consumption_accumulates():

    system = PneumaticSystem()

    cylinder = create_cylinder()
    cylinder.extend()

    system.update(1.0, [cylinder])

    assert system.total_air_consumed_liters > 0


def test_pressure_synchronization():

    system = PneumaticSystem(
        supply_pressure_mpa=0.3
    )

    cylinder = create_cylinder()

    system.update(0.1, [cylinder])

    assert cylinder.pressure == 0.3


def test_invalid_pressure():

    system = PneumaticSystem()

    with pytest.raises(ValueError):
        system.set_supply_pressure(-0.1)
