# Machine sequence and state transition


class MachineController:

    def __init__(self, machine):

        self.machine = machine

        self.active_step = 0
        self.cycle_complete = False

        self.gripper_timer = 0.0

    def update(self, dt: float):

        m = self.machine

        if self.cycle_complete:
            return

        if self.active_step == 0:

            if m.axis_x.direction != "retract":
                m.axis_x.retract()

            if m.axis_z.direction != "retract":
                m.axis_z.retract()

            if m.gripper.command != "open":
                m.gripper.open()

            if (
                m.axis_x.is_retracted
                and m.axis_z.is_retracted
                and not m.gripper.is_closed
            ):
                self.active_step = 1
    # Now the controller only sends the gripper command when necessary, and it waits for the gripper to finish opening.
    
        # if self.active_step == 0:

        #     m.axis_x.retract()
        #     m.axis_z.retract()
        #     m.gripper.open()

        #     if m.axis_x.is_retracted and m.axis_z.is_retracted:
        #         self.active_step = 1

        elif self.active_step == 1:

            m.axis_x.extend()

            if m.axis_x.is_extended:
                m.axis_x.stop()
                self.active_step = 2

        elif self.active_step == 2:

            m.axis_z.extend()

            if m.axis_z.is_extended:
                m.axis_z.stop()
                self.active_step = 3

        elif self.active_step == 3:

            if m.gripper.command != "close":
                m.gripper.close()

            if m.gripper.is_closed:
                self.active_step = 4

        elif self.active_step == 4:

            m.axis_z.retract()

            if m.axis_z.is_retracted:
                m.axis_z.stop()
                self.active_step = 5

        elif self.active_step == 5:

            m.axis_x.retract()

            if m.axis_x.is_retracted:
                m.axis_x.stop()
                self.active_step = 6

        elif self.active_step == 6:

            m.axis_z.extend()

            if m.axis_z.is_extended:
                m.axis_z.stop()
                self.active_step = 7

        elif self.active_step == 7:

            if m.gripper.command != "open":
                m.gripper.open()

            if not m.gripper.is_closed:
                self.active_step = 8

        elif self.active_step == 8:

            m.axis_z.retract()

            if m.axis_z.is_retracted:
                m.axis_z.stop()
                self.active_step = 9

        elif self.active_step == 9:

            self.cycle_complete = True

    def get_state(self):

        return {
            "active_step": self.active_step,
            "cycle_complete": self.cycle_complete
        }

# Important: This controller advances one logical step per update. We will test it with the machine timestep and then 
# improve it into a more robust state machine with explicit transitions, timeouts and safety checks.