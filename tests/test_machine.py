
from core.machine import PneumaticMachine
from core.controller import MachineController


def test_machine_initial_state():

    machine = PneumaticMachine()

    assert machine.axis_x.is_retracted
    assert machine.axis_z.is_retracted
    assert not machine.gripper.is_closed


def test_machine_advances():

    machine = PneumaticMachine()

    machine.step(0.02)

    assert machine.elapsed_time == 0.02


def test_complete_pick_and_place_cycle():

    machine = PneumaticMachine()
    controller = MachineController(machine)

    for _ in range(5000):

        controller.update(0.02)
        machine.step(0.02)

        if controller.cycle_complete:
            break

    assert controller.cycle_complete
    assert machine.axis_x.is_retracted
    assert machine.axis_z.is_retracted
    assert not machine.gripper.is_closed


def test_controller_homes_closed_gripper():

    machine = PneumaticMachine()

    # Simulate a machine starting with its gripper closed
    machine.gripper.is_closed = True
    machine.gripper.command = "close"

    controller = MachineController(machine)

    for _ in range(100):

        controller.update(0.02)
        machine.step(0.02)

        if controller.active_step == 1:
            break

    assert not machine.gripper.is_closed
    assert controller.active_step == 1
