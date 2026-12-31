
class PneumaticGripper:

    def __init__(self, operation_time: float = 0.3):

        self.operation_time = operation_time

        self.is_closed = False
        self.command = "open"

        self.elapsed_time = 0.0

    def open(self):

        self.command = "open"
        self.elapsed_time = 0.0

    def close(self):

        self.command = "close"
        self.elapsed_time = 0.0

    def update(self, dt: float):

        if dt <= 0:
            raise ValueError("Time step must be positive.")

        if self.command == "open" and not self.is_closed:
            return

        if self.command == "close" and self.is_closed:
            return

        self.elapsed_time += dt

        if self.elapsed_time >= self.operation_time:

            self.is_closed = self.command == "close"

    def get_state(self):

        return {
            "is_closed": self.is_closed,
            "command": self.command,
            "elapsed_time": self.elapsed_time
        }
# This is a simplified gripper model. We aren't modelling gripping force or object slippage yet.