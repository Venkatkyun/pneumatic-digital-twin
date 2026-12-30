
from core.cylinder import PneumaticCylinder


def create_cylinder():

    return PneumaticCylinder(
        name="Axis X",
        bore_mm=25,
        rod_mm=10,
        stroke_mm=200,
        extension_speed=0.25,
        retraction_speed=0.30
    )


def test_initial_position():

    cylinder = create_cylinder()

    assert cylinder.position_mm == 0
    assert cylinder.is_retracted


def test_extension():

    cylinder = create_cylinder()

    cylinder.extend()

    for _ in range(80):
        cylinder.update(0.1)

    assert cylinder.is_extended
    assert cylinder.position_mm == 200


def test_retraction():

    cylinder = create_cylinder()

    cylinder.extend()

    for _ in range(80):
        cylinder.update(0.1)

    cylinder.retract()

    for _ in range(80):
        cylinder.update(0.1)

    assert cylinder.is_retracted
    assert cylinder.position_mm == 0


def test_pressure_drop_reduces_speed():

    cylinder = create_cylinder()

    cylinder.pressure = 0.25
    cylinder.extend()

    cylinder.update(1.0)

    assert cylinder.position_mm == 125


def test_position_never_exceeds_stroke():

    cylinder = create_cylinder()

    cylinder.extend()

    for _ in range(100):
        cylinder.update(0.1)

    assert cylinder.position_mm <= 200


def test_stop():

    cylinder = create_cylinder()

    cylinder.extend()
    cylinder.update(1.0)

    cylinder.stop()

    previous_position = cylinder.position

    cylinder.update(1.0)

    assert cylinder.position == previous_position


def test_invalid_time_step():

    cylinder = create_cylinder()

    try:
        cylinder.update(0)
        assert False, "Expected ValueError"
    except ValueError:
        pass

def test_endpoint_precision():

    cylinder = create_cylinder()

    cylinder.extend()

    for _ in range(8):
        cylinder.update(0.1)

    assert cylinder.position_mm == 200.0
    assert cylinder.is_extended