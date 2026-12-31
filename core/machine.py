
from core.cylinder import PneumaticCylinder
from core.pneumatic_system import PneumaticSystem
from core.gripper import PneumaticGripper

from core.faults import FaultManager

class PneumaticMachine:

    def __init__(self):

        self.axis_x = PneumaticCylinder(
            name="Axis X",
            bore_mm=25,
            rod_mm=10,
            stroke_mm=200,
            extension_speed=0.25,
            retraction_speed=0.30
        )

        self.axis_z = PneumaticCylinder(
            name="Axis Z",
            bore_mm=20,
            rod_mm=8,
            stroke_mm=100,
            extension_speed=0.20,
            retraction_speed=0.25
        )

        self.pneumatic_system = PneumaticSystem()

        self.fault_manager = FaultManager(self.pneumatic_system)

        self.gripper = PneumaticGripper()

        self.elapsed_time = 0.0

    def step(self, dt: float):

        if dt <= 0:
            raise ValueError("Time step must be positive.")

        # Update pneumatic supply and cylinder pressure
        self.pneumatic_system.update(
            dt,
            [self.axis_x, self.axis_z]
        )

        # Advance actuator movement
        self.axis_x.update(dt)
        self.axis_z.update(dt)

        # Advance gripper
        self.gripper.update(dt)

        self.elapsed_time += dt

    def get_state(self):

        return {
            "time": self.elapsed_time,
            "axis_x": self.axis_x.get_state(),
            "axis_z": self.axis_z.get_state(),
            "gripper": self.gripper.get_state(),
            "pneumatic_system":
                self.pneumatic_system.get_state(),
            "faults": self.fault_manager.get_state()
        }
# The step(dt) method is particularly important. Every component advances using the same simulation timestep.