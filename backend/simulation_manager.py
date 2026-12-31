
from core.machine import PneumaticMachine
from core.controller import MachineController


class SimulationManager:

    def __init__(self, dt=0.02):
        self.dt = dt
        self.running = False

        self.reset()

    def reset(self):
        self.machine = PneumaticMachine()
        self.controller = MachineController(self.machine)
        self.running = False

    def start(self):
        self.running = True

    def stop(self):
        self.running = False


    def step(self):

        if not self.running:
            return self.get_state()

        # Don't advance an already completed cycle
        if self.controller.cycle_complete:
            self.running = False
            return self.get_state()

        # Update controller commands
        self.controller.update(self.dt)

        # Advance physical simulation
        self.machine.step(self.dt)

        # Automatically pause after cycle completion
        if self.controller.cycle_complete:
            self.running = False

        return self.get_state()


    def get_state(self):

        state = self.machine.get_state()

        state["controller"] = {
            "active_step": self.controller.active_step,
            "cycle_complete": self.controller.cycle_complete
        }

        state["running"] = self.running

        return state
