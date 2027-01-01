# pressure drop, leakage and valve delay

class FaultManager:

    def __init__(self, machine):
        self.machine = machine
        self.pneumatic_system = machine.pneumatic_system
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

    def apply_air_leakage(self, leakage_rate=0.05):
        if leakage_rate < 0:
            raise ValueError("Leakage rate cannot be negative")

        self.pneumatic_system.leakage_rate = leakage_rate

        self.active_faults["air_leakage"] = {
            "active": True,
            "leakage_rate": leakage_rate
        }

    def clear_air_leakage(self):
        self.pneumatic_system.leakage_rate = 0.0
        self.pneumatic_system.leakage_flow_lpm = 0.0
        self.active_faults["air_leakage"] = {
            "active": False,
            "leakage_rate": 0.0
        }

    def apply_actuator_slowdown(self, axis="both", slowdown_factor=0.5):
        if axis not in ["x", "z", "both"]:
            raise ValueError("Axis must be 'x', 'z', or 'both'")

        if not 0 < slowdown_factor <= 1:
            raise ValueError("Slowdown factor must be between 0 and 1")

        # Clear any previously active slowdown first
        self.clear_actuator_slowdown()

        targets = ["x", "z"] if axis == "both" else [axis]

        for target in targets:
            cylinder = (
                self.machine.axis_x if target == "x"
                else self.machine.axis_z
            )

            cylinder.extension_speed *= slowdown_factor
            cylinder.retraction_speed *= slowdown_factor

        self.active_faults["actuator_slowdown"] = {
            "active": True,
            "axis": axis,
            "slowdown_factor": slowdown_factor
        }


    def clear_actuator_slowdown(self):
        fault = self.active_faults.get("actuator_slowdown")

        if fault and fault["active"]:
            axis = fault["axis"]
            factor = fault["slowdown_factor"]

            targets = ["x", "z"] if axis == "both" else [axis]

            for target in targets:
                cylinder = (
                    self.machine.axis_x if target == "x"
                    else self.machine.axis_z
                )

                cylinder.extension_speed /= factor
                cylinder.retraction_speed /= factor

        self.active_faults["actuator_slowdown"] = {
            "active": False,
            "axis": None,
            "slowdown_factor": 1.0
        }