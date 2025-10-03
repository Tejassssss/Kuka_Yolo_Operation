import time
import sys
import rti.connextdds as dds # type: ignore
from OperationDDS import HapticController
from Kuka_arm_pos import com_medacuity_communication_CurrentArmPosition
import socket
from itertools import islice
import struct
import numpy as np # type: ignore

#Constants
DOMAIN_ID = 90
QOS_FILE = "Operation.xml"
QOS_PROFILE = "OperationDDS_Library::UserInterfaceWpfParticipantProfile"
CLASSES = sorted([
    "apple", "bone", "bread", "bucket", "butterfly", "heart", "horse", "icecream", "pencil", "rib", "wishbone", "wrench",
    "apple_hole", "band_hole", "bone_hole", "bread_hole", "bucket_hole", "butterfly_hole", "heart_hole", "horse_hole", "icecream_hole", "pencil_hole", "rib_hole", "wishbone_hole", "wrench_hole"
])
CAM_RES = [640, 480]

class Haptic_Emulator:

    def __init__(self, domain_id:int=90, qos_file:str=QOS_FILE, qos_profile:str=QOS_PROFILE):
        self.domain_id = domain_id
        self.qos_provider = dds.QosProvider(qos_file)
        self.qos = self.qos_provider.participant_qos_from_profile(qos_profile)

        participant = dds.DomainParticipant(self.domain_id, self.qos)
        topic = dds.Topic(participant, "haptics_motion_command", HapticController.MotionCommand)
        self.writer = dds.DataWriter(participant.implicit_publisher, topic)

    def ideal_y(self, arm_z: float) -> float:
        """Calculate the ideal Y position based on the arm's Z position."""
        return (-559 + 4.41 * arm_z + -4.92E-03 * arm_z**2) + 10

    # @staticmethod
    def publish(self, vector, gripper=0.0):
        vector = [vector[0], vector[2], vector[1]]  # Adjusting the order to match the expected format
        self.writer.write(HapticController.MotionCommand(direction=vector, orientation = [0.0, 0.0, 0.0], velocity=0.0, gripper=gripper))
        # print(f"Emulating Haptic Controller with vector: {vector}")


class Arm_Position:
    def __init__(self, domain_id:int=90, qos_file:str=QOS_FILE, qos_profile:str=QOS_PROFILE):
        self.domain_id = domain_id
        self.qos_provider = dds.QosProvider(qos_file)
        self.qos = self.qos_provider.participant_qos_from_profile(qos_profile)

        participant = dds.DomainParticipant(self.domain_id, self.qos)
        topic = dds.Topic(participant, "current_arm_position", com_medacuity_communication_CurrentArmPosition)
        self.reader = dds.DataReader(participant.implicit_subscriber, topic)

    def subscribe(self):
        # print("Subscribed to Kuka Arm Positions")
        sample = self.reader.take_data()
        if sample:
            for data in sample:
                # print(
                #     f"Arm Position - X: {data.x:.2f}, Y: {data.y:.2f}, Z: {data.z:.2f}, "
                #     f"A: {data.a:.2f}, B: {data.b:.2f}, C: {data.c:.2f}, Gripper: {data.gripper:.2f}"
                # )
                return [data.y, data.x, data.z, data.a, data.b, data.c, data.gripper]

class Game_Pieces:
    def __init__(self, UDP_IP:str="0.0.0.0", UDP_PORT:int=5001):
        self.UDP_IP = UDP_IP
        self.UDP_PORT = UDP_PORT
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((self.UDP_IP, self.UDP_PORT))
    
    def receive_data(self):
        data, addr = self.sock.recvfrom(604)
        no_boxes, thing1, thing2, thing3 = np.frombuffer(data[:4], dtype=np.uint8)
        new_data = data[4:]
        format_string = '<IIIIfI'
        struct_size = struct.calcsize(format_string)
        bboxes = np.empty((25, 6), dtype=np.int16)
        for x, y, w, h, score, label in islice(struct.iter_unpack(format_string, new_data), no_boxes):
            bboxes[label] = (x, y, w, h, int(100*score), label)
            # print(f"Detected object: {CLASSES[label]} | Position: (x={x}, y={y}, w={w}, h={h}) | Confidence: {int(100*score)}% | Label: {label}")
        return bboxes
    
class State_Machine:
    def __init__(self, current_state: str = "Idle_Piece"):
        valid_states = ["Idle_Piece", "Moving", "Gripping", "Rising", "Idle_Board", "Lowering", "Placing", "Resetting", "Blank"]
        self.current_state = current_state
        self.valid_states = valid_states

    def transition_to(self, new_state: str):
        if new_state not in self.valid_states:
            raise ValueError(f"Invalid state transition from {self.current_state} to {new_state}")
        print(f"Transitioning from {self.current_state} to {new_state}")
        self.current_state = new_state
        return self.current_state

    def get_current_state(self) -> str:
        return self.current_state
    

if __name__ == "__main__":
    State_Machine = State_Machine(current_state="Resetting")
    Kuka_Emulator = Haptic_Emulator()
    Kuka_Positions = Arm_Position()
    Game_Pieces_Receiver = Game_Pieces()
    kx, ky, kz, kg = 0.0, 0.0, 0.0, 0.0
    current_goal = -1
    goal_pieces = ["butterfly", "wrench", "wishbone"]
    goal_piece = goal_pieces[current_goal]
    if goal_piece not in CLASSES:
        print(f"Error: {goal_piece} is not a valid class. Valid classes are: {CLASSES}")
        sys.exit(1)

    while True:
        start_time = time.time()
        if State_Machine.get_current_state() == "Idle_Piece":
            kx, ky, kz, kg = 0.0, 0.0, 0.0, 0.0
            Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
            bboxes = Game_Pieces_Receiver.receive_data()
            class_idx = CLASSES.index(goal_piece)
            # print(bboxes)
            if bboxes[class_idx, 5] == class_idx:
                print(f"Found {goal_piece} at position: {bboxes[class_idx, :4]}")
                State_Machine.transition_to("Moving")
            # else:
                # print(f"{goal_piece} not found. Waiting for it to appear.")

        if State_Machine.get_current_state() == "Moving":
            arm_pos = Kuka_Positions.subscribe()
            bboxes = Game_Pieces_Receiver.receive_data()
            class_idx = CLASSES.index(goal_piece)
            if arm_pos is not None and bboxes[class_idx, 5] == class_idx:
                ideal_y = Kuka_Emulator.ideal_y(arm_pos[2]) - 90
                kx = -1.0 if bboxes[class_idx, 0] < (CAM_RES[0] / 2)-15 else 1.0 if bboxes[class_idx, 0] > (CAM_RES[0] / 2)+15 else 0.0
                ky = -1.0 if bboxes[class_idx, 1] < ideal_y - 10 else 1.0 if bboxes[class_idx, 1] > ideal_y + 10 else 0.0
                kz = -2.0 if arm_pos[2] > 250 else (0.0 if arm_pos[2] < 220 else -0.5)
                kg = 0.0
                if abs(kz) < 0.1:
                    kx = kx/2
                    ky = ky/2
                    kg = -1.0
                Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
                if arm_pos[6] < 2.0:
                    State_Machine.transition_to("Gripping")
                # if abs(ky) < 0.1 and abs(kx) < 0.1 and abs(kz) < 0.1:
                #     print(f"Reached position for {goal_piece}.")
                #     State_Machine.transition_to("Gripping")
            else:
                kx, ky, kz, kg = 0.0, 0.0, 0.0, 0.0
                Kuka_Emulator.publish([kx, ky, kz], gripper=kg)

        if State_Machine.get_current_state() == "Gripping":
            arm_pos = Kuka_Positions.subscribe()
            if arm_pos is not None and arm_pos[6] > 1.0:
                kx, ky, kz, kg = 0.0, 0.0, 0.0, -1.0
                Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
            elif arm_pos is not None and arm_pos[6] <= 1.0:
                print(f"Gripped {goal_piece}.")
                State_Machine.transition_to("Rising")
        
        if State_Machine.get_current_state() == "Rising":
            arm_pos = Kuka_Positions.subscribe()
            if arm_pos is not None and arm_pos[2] < 300.0:
                kz, kg = 2.0, -1.0
            if arm_pos is not None and arm_pos[0] <= 10.0:
                kx = -2.0
            elif arm_pos is not None and arm_pos[0] >= 20.0:
                kx = 2.0
            else:
                kx = 0.0
            if arm_pos is not None and arm_pos[1] >= 480.0:
                ky = 2.0
            elif arm_pos is not None and arm_pos[1] <= 460.0:
                ky = -2.0
            else:
                ky = 0.0
            if arm_pos is not None and arm_pos[2] >= 300.0 and abs(kx) < 0.1:
                kx, ky, kz, kg = 0.0, 0.0, 0.0, -1.0
                print(f"Risen with {goal_piece}.")
                            # Clear the UDP stream before processing new data
                try:
                    self = Game_Pieces_Receiver  # for clarity
                    self.sock.setblocking(0)
                    while True:
                        try:
                            self.sock.recvfrom(604)
                        except BlockingIOError:
                            break
                finally:
                    self.sock.setblocking(1)
                State_Machine.transition_to("Idle_Board")
            
            Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
        
        if State_Machine.get_current_state() == "Idle_Board":
            kx, ky, kz, kg = 0.0, 0.0, 0.0, 0.0
            Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
            bboxes = Game_Pieces_Receiver.receive_data()
            goal_slot = goal_piece + "_hole"
            if goal_slot not in CLASSES:
                print(f"Error: {goal_slot} is not a valid class. Valid classes are: {CLASSES}")
                sys.exit(1)
            class_idx = CLASSES.index(goal_slot)
            # print(bboxes)
            if bboxes[class_idx, 5] == class_idx:
                print(f"Found {goal_slot} at position: {bboxes[class_idx, :4]}")
                State_Machine.transition_to("Lowering")
            # else:
                # print(f"{goal_slot} not found. Waiting for it to appear.")

        if State_Machine.get_current_state() == "Lowering":
            arm_pos = Kuka_Positions.subscribe()
            bboxes = Game_Pieces_Receiver.receive_data()
            goal_slot = goal_piece + "_hole"
            class_idx = CLASSES.index(goal_slot)
            if arm_pos is not None and bboxes[class_idx, 5] == class_idx:
                ideal_y = Kuka_Emulator.ideal_y(arm_pos[2])+15
                kx = -1.0 if bboxes[class_idx, 0] < (CAM_RES[0] / 2)-15 else 1.0 if bboxes[class_idx, 0] > (CAM_RES[0] / 2)+15 else 0.0
                ky = -1.0 if bboxes[class_idx, 1] < ideal_y - 15 else 1.0 if bboxes[class_idx, 1] > ideal_y + 15 else 0.0
                kz = -0.5 if arm_pos[2] > 250 else 0.0
                kg = 0.0
                Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
                if abs(ky) < 0.1 and abs(kx) < 0.1 and abs(kz) < 0.1:
                    print(f"Reached position for {goal_slot}.")
                    State_Machine.transition_to("Placing")

        if State_Machine.get_current_state() == "Placing":
            arm_pos = Kuka_Positions.subscribe()
            if arm_pos is not None and arm_pos[2] > 190.0:
                kz, kg = -0.5, -1.0
                Kuka_Emulator.publish([0.0, 0.0, kz], gripper=kg)
            elif arm_pos is not None and arm_pos[2] <= 190.0:
                kz, kg = 0.0, 0.0
                if arm_pos is not None and arm_pos[6] < 40.0:
                    kx, ky, kz, kg = 0.0, 0.0, 0.0, 1.0
                    Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
                elif arm_pos is not None and arm_pos[6] >= 40.0:
                    print(f"Placed {goal_piece} in {goal_slot}.")
                    State_Machine.transition_to("Resetting")
        
        if State_Machine.get_current_state() == "Resetting":
            kx, ky, kz, kg = 0.0, 0.0, 0.0, 1.0
            arm_pos = Kuka_Positions.subscribe()
            if arm_pos is not None:
                kx = 2.0 if arm_pos[0] > -200.0 else -2.0 if arm_pos[0] < -220.0 else 0.0
                ky = -2.0 if arm_pos[1] < 480.0 else 2.0 if arm_pos[1] > 510.0 else 0.0
                kz = 4.0 if arm_pos[2] < 350.0 else -4.0 if arm_pos[2] >= 400.0 else 0.0
                Kuka_Emulator.publish([kx, ky, kz], gripper=kg)
            if arm_pos is not None and abs(kx) < 0.1 and abs(ky) < 0.1 and abs(kz) < 0.1:
                print(f"Reset for next piece.")
                if current_goal < len(goal_pieces) - 1:
                    current_goal += 1
                    goal_piece = goal_pieces[current_goal]
                else:
                    print("All Pieces Placed.")
                    break
                try:
                    self = Game_Pieces_Receiver  # for clarity
                    self.sock.setblocking(0)
                    while True:
                        try:
                            self.sock.recvfrom(604)
                        except BlockingIOError:
                            break
                finally:
                    self.sock.setblocking(1)
                State_Machine.transition_to("Idle_Piece")




        elapsed = time.time() - start_time
        sleep_time = max(0, 0.033 - elapsed)
        time.sleep(sleep_time)
