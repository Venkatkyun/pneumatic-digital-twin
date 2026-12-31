# pressure drop, leakage and valve delay

class FaultManager:

    def __init__(self, pneumatic_system):
        self.pneumatic_system = pneumatic_system
        self.active_faults = {}

    def apply_pressure_drop(self, pressure):
        self.pneumatic_system.set_supply_pressure(pressure)

        self.active_faults["pressure_drop"] = {
            "active": True,
            "pressure_mpa": pressure
        }

    def clear_pressure_drop(self):
        self.pneumatic_system.set_supply_pressure(0.5)

        self.active_faults["pressure_drop"] = {
            "active": False,
            "pressure_mpa": 0.5
        }

    def get_state(self):
        return self.active_faults