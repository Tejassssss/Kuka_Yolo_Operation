
# WARNING: THIS FILE IS AUTO-GENERATED. DO NOT MODIFY.

# This file was generated from Kuka_arm_pos.idl
# using RTI Code Generator (rtiddsgen) version 4.3.0.
# The rtiddsgen tool is part of the RTI Connext DDS distribution.
# For more information, type 'rtiddsgen -help' at a command shell
# or consult the Code Generator User's Manual.

from dataclasses import field
from typing import Union, Sequence, Optional
import rti.idl as idl
from enum import IntEnum
import sys
import os


DdsEntities = idl.get_module("DdsEntities")

DdsEntities_Constants = idl.get_module("DdsEntities_Constants")

DdsEntities.Constants = DdsEntities_Constants

DdsEntities_Constants_DP_LIBRARY_NAME = "MedicalDemoParticipantLibrary"

DdsEntities.Constants.DP_LIBRARY_NAME = DdsEntities_Constants_DP_LIBRARY_NAME

DdsEntities_Constants_DP_ARM_CONTROLLER_NAME = "dp/ArmController"

DdsEntities.Constants.DP_ARM_CONTROLLER_NAME = DdsEntities_Constants_DP_ARM_CONTROLLER_NAME

DdsEntities_Constants_DP_ARM_NAME = "dp/Arm"

DdsEntities.Constants.DP_ARM_NAME = DdsEntities_Constants_DP_ARM_NAME

DdsEntities_Constants_DP_ORCHESTRATOR_NAME = "dp/Orchestrator"

DdsEntities.Constants.DP_ORCHESTRATOR_NAME = DdsEntities_Constants_DP_ORCHESTRATOR_NAME

DdsEntities_Constants_DP_PATIENT_MONITOR_NAME = "dp/PatientMonitor"

DdsEntities.Constants.DP_PATIENT_MONITOR_NAME = DdsEntities_Constants_DP_PATIENT_MONITOR_NAME

DdsEntities_Constants_DP_PATIENT_SENSOR_NAME = "dp/PatientSensor"

DdsEntities.Constants.DP_PATIENT_SENSOR_NAME = DdsEntities_Constants_DP_PATIENT_SENSOR_NAME

DdsEntities_Constants_SEPARATOR = "::"

DdsEntities.Constants.SEPARATOR = DdsEntities_Constants_SEPARATOR

DdsEntities_Constants_PUBLISHER_NAME = "p/publisher"

DdsEntities.Constants.PUBLISHER_NAME = DdsEntities_Constants_PUBLISHER_NAME

DdsEntities_Constants_SUBSCRIBER_NAME = "s/subscriber"

DdsEntities.Constants.SUBSCRIBER_NAME = DdsEntities_Constants_SUBSCRIBER_NAME

DdsEntities_Constants_DW_PREFIX = "dw/"

DdsEntities.Constants.DW_PREFIX = DdsEntities_Constants_DW_PREFIX

DdsEntities_Constants_DR_PREFIX = "dr/"

DdsEntities.Constants.DR_PREFIX = DdsEntities_Constants_DR_PREFIX

DdsEntities_Constants_ENDPOINT_MOTOR_CONTROL_NAME = "MotorControl"

DdsEntities.Constants.ENDPOINT_MOTOR_CONTROL_NAME = DdsEntities_Constants_ENDPOINT_MOTOR_CONTROL_NAME

DdsEntities_Constants_ENDPOINT_DEVICE_STATUS_NAME = "DeviceStatus"

DdsEntities.Constants.ENDPOINT_DEVICE_STATUS_NAME = DdsEntities_Constants_ENDPOINT_DEVICE_STATUS_NAME

DdsEntities_Constants_ENDPOINT_DEVICE_HEARTBEAT_NAME = "DeviceHeartbeat"

DdsEntities.Constants.ENDPOINT_DEVICE_HEARTBEAT_NAME = DdsEntities_Constants_ENDPOINT_DEVICE_HEARTBEAT_NAME

DdsEntities_Constants_ENDPOINT_DEVICE_COMMAND_NAME = "DeviceCommand"

DdsEntities.Constants.ENDPOINT_DEVICE_COMMAND_NAME = DdsEntities_Constants_ENDPOINT_DEVICE_COMMAND_NAME

DdsEntities_Constants_ENDPOINT_VITALS_NAME = "Vitals"

DdsEntities.Constants.ENDPOINT_VITALS_NAME = DdsEntities_Constants_ENDPOINT_VITALS_NAME

Common = idl.get_module("Common")

@idl.enum
class Common_DeviceStatuses(IntEnum):
    DEV_ON = 0
    DEV_OFF = 1
    DEV_PAUSED = 2
    DEV_ERROR = 3

Common.DeviceStatuses = Common_DeviceStatuses

@idl.enum
class Common_DeviceType(IntEnum):
    ARM_CONTROLLER = 0
    ARM = 1
    VIDEO_PUB = 2
    VIDEO_SUB = 3
    PATIENT_MONITOR = 4
    PATIENT_SENSOR = 5

Common.DeviceType = Common_DeviceType

@idl.struct(
    type_annotations = [idl.type_name("Common::DeviceStatus")],
    member_annotations = {
        'device': [idl.key, ],
    }
)
class Common_DeviceStatus:
    device: Common.DeviceType = Common.DeviceType.ARM_CONTROLLER
    status: Common.DeviceStatuses = Common.DeviceStatuses.DEV_ON

Common.DeviceStatus = Common_DeviceStatus

@idl.struct(
    type_annotations = [idl.type_name("Common::DeviceHeartbeat")],
    member_annotations = {
        'device': [idl.key, ],
    }
)
class Common_DeviceHeartbeat:
    device: Common.DeviceType = Common.DeviceType.ARM_CONTROLLER

Common.DeviceHeartbeat = Common_DeviceHeartbeat

SurgicalRobot = idl.get_module("SurgicalRobot")

@idl.enum
class SurgicalRobot_Motors(IntEnum):
    BASE = 0
    SHOULDER = 1
    ELBOW = 2
    WRIST = 3
    HAND = 4

SurgicalRobot.Motors = SurgicalRobot_Motors

@idl.enum
class SurgicalRobot_MotorDirections(IntEnum):
    STATIONARY = 0
    INCREMENT = 1
    DECREMENT = 2

SurgicalRobot.MotorDirections = SurgicalRobot_MotorDirections

@idl.struct(
    type_annotations = [idl.type_name("SurgicalRobot::MotorControl")],
    member_annotations = {
        'id': [idl.key, ],
    }
)
class SurgicalRobot_MotorControl:
    id: SurgicalRobot.Motors = SurgicalRobot.Motors.BASE
    direction: SurgicalRobot.MotorDirections = SurgicalRobot.MotorDirections.STATIONARY

SurgicalRobot.MotorControl = SurgicalRobot_MotorControl

Orchestrator = idl.get_module("Orchestrator")

@idl.enum
class Orchestrator_DeviceCommands(IntEnum):
    START = 0
    SHUTDOWN = 1
    PAUSE = 2

Orchestrator.DeviceCommands = Orchestrator_DeviceCommands

@idl.struct(
    type_annotations = [idl.type_name("Orchestrator::DeviceCommand")],
    member_annotations = {
        'device': [idl.key, ],
    }
)
class Orchestrator_DeviceCommand:
    device: Common.DeviceType = Common.DeviceType.ARM_CONTROLLER
    command: Orchestrator.DeviceCommands = Orchestrator.DeviceCommands.START

Orchestrator.DeviceCommand = Orchestrator_DeviceCommand

PatientMonitor = idl.get_module("PatientMonitor")

@idl.struct(
    type_annotations = [idl.type_name("PatientMonitor::Vitals")],
    member_annotations = {
        'patient_name': [idl.key, idl.bound(20)],
    }
)
class PatientMonitor_Vitals:
    patient_name: str = ""
    hr: idl.int32 = 0
    spo2: idl.int32 = 0
    etco2: idl.int32 = 0
    nibp_s: idl.int32 = 0
    nibp_d: idl.int32 = 0

PatientMonitor.Vitals = PatientMonitor_Vitals

System = idl.get_module("System")

@idl.enum
class System_StateType(IntEnum):
    INITIALIZING = 0
    CALIBRATING = 1
    IDLE = 2
    RUNNING = 3
    PAUSED = 4
    HANDGUIDING = 5
    SAFE = 6

System.StateType = System_StateType

@idl.struct(
    type_annotations = [idl.type_name("System::State")],
    member_annotations = {
        'status': [idl.key, ],
    }
)
class System_State:
    status: System.StateType = System.StateType.INITIALIZING

System.State = System_State

Application = idl.get_module("Application")

@idl.enum
class Application_Type(IntEnum):
    KUKA = 0
    MSP = 1
    UI_QT = 2
    UI_WPF = 3

Application.Type = Application_Type

@idl.enum
class Application_StateType(IntEnum):
    STATE_OFFLINE = 0
    STATE_READY = 1
    STATE_STARTING = 2
    STATE_ON = 3
    STATE_ERROR = 4
    STATE_SHUTDOWN = 5

Application.StateType = Application_StateType

Logging = idl.get_module("Logging")

Logging_MAX_CATEGORY_LENGTH = 512

Logging.MAX_CATEGORY_LENGTH = Logging_MAX_CATEGORY_LENGTH

Logging_MAX_LOG_MESSAGE_LENGTH = 4096

Logging.MAX_LOG_MESSAGE_LENGTH = Logging_MAX_LOG_MESSAGE_LENGTH

@idl.enum
class Logging_Severity(IntEnum):
    LOG_DEBUG = 0
    LOG_INFO = 1
    LOG_WARN = 2
    LOG_ERROR = 3
    MAX_LOG_LEVELS = 4

Logging.Severity = Logging_Severity

@idl.struct(
    type_annotations = [idl.type_name("Logging::Message")],
    member_annotations = {
        'source': [idl.key, ],
        'category': [idl.bound(Logging.MAX_CATEGORY_LENGTH)],
        'message': [idl.bound(Logging.MAX_LOG_MESSAGE_LENGTH)],
    }
)
class Logging_Message:
    source: Common.DeviceType = Common.DeviceType.ARM_CONTROLLER
    status: Logging.Severity = Logging.Severity.LOG_DEBUG
    category: str = ""
    message: str = ""

Logging.Message = Logging_Message

SafetyProcessor = idl.get_module("SafetyProcessor")

@idl.enum
class SafetyProcessor_ModeType(IntEnum):
    CARTESIAN = 0
    TROCAR = 1
    JOINT = 2

SafetyProcessor.ModeType = SafetyProcessor_ModeType

@idl.enum
class SafetyProcessor_CommandType(IntEnum):
    SET_MODE = 0
    GET_MODE = 1
    PAUSE = 2
    CONTINUE = 3
    STOP = 4
    GET_SCRIPTS = 5
    RUN_SCRIPT = 6
    GET_POSES = 7
    STRIKE_A_POSE = 8
    RUN_BRAKE_TEST = 9
    CLEAR_ALERT = 10
    SET_ESTOP = 11
    CLEAR_ESTOP = 12
    ACK_ESTOP = 13

SafetyProcessor.CommandType = SafetyProcessor_CommandType

@idl.struct(
    type_annotations = [idl.type_name("SafetyProcessor::Command")],
    member_annotations = {
        'command': [idl.key, ],
        'script_name': [idl.bound(255)],
    }
)
class SafetyProcessor_Command:
    command: SafetyProcessor.CommandType = SafetyProcessor.CommandType.SET_MODE
    mode: Optional[SafetyProcessor.ModeType] = None
    script_name: Optional[str] = None

SafetyProcessor.Command = SafetyProcessor_Command

@idl.enum
class SafetyProcessor_StateType(IntEnum):
    IDLE = 0
    CARTESIAN_MODE = 1
    PAUSED_CARTESIAN_MODE = 2
    RUNNING_SCRIPT = 3
    PAUSED_SCRIPT = 4
    RUNNING_BRAKE_TEST = 5
    PAUSED_BRAKE_TEST = 6
    HW_ESTOP_SET = 7
    SW_ESTOP_SET = 8
    ESTOP_CLEARED = 9

SafetyProcessor.StateType = SafetyProcessor_StateType

@idl.struct(
    type_annotations = [idl.type_name("SafetyProcessor::State")],
    member_annotations = {
        'state': [idl.key, ],
    }
)
class SafetyProcessor_State:
    state: SafetyProcessor.StateType = SafetyProcessor.StateType.IDLE

SafetyProcessor.State = SafetyProcessor_State

@idl.enum
class SafetyProcessor_QueryType(IntEnum):
    SCRIPT = 0
    POSE = 1

SafetyProcessor.QueryType = SafetyProcessor_QueryType

@idl.struct(
    type_annotations = [idl.type_name("SafetyProcessor::QueryItems")],
    member_annotations = {
        'query_type': [idl.key, ],
    }
)
class SafetyProcessor_QueryItems:
    query_type: SafetyProcessor.QueryType = SafetyProcessor.QueryType.SCRIPT

SafetyProcessor.QueryItems = SafetyProcessor_QueryItems

@idl.struct(
    type_annotations = [idl.type_name("SafetyProcessor::ItemList")],
    member_annotations = {
        'item_type': [idl.key, ],
        'items': [idl.bound(100), idl.element_annotations([idl.bound(255)])],
    }
)
class SafetyProcessor_ItemList:
    item_type: SafetyProcessor.QueryType = SafetyProcessor.QueryType.SCRIPT
    items: Sequence[str] = field(default_factory = list)

SafetyProcessor.ItemList = SafetyProcessor_ItemList

@idl.struct(
    type_annotations = [idl.type_name("SafetyProcessor::MotionCommand")],
    member_annotations = {
        'direction': [idl.bound(3)],
        'orientation': [idl.bound(3)],
    }
)
class SafetyProcessor_MotionCommand:
    direction: Sequence[float] = field(default_factory = idl.array_factory(float))
    orientation: Sequence[float] = field(default_factory = idl.array_factory(float))
    velocity: float = 0.0

SafetyProcessor.MotionCommand = SafetyProcessor_MotionCommand

XHapticControllerX = idl.get_module("XHapticControllerX")

@idl.enum
class XHapticControllerX_LedColorType(IntEnum):
    OFF = 0
    RED = 1
    BLUE = 2
    GREEN = 3

XHapticControllerX.LedColorType = XHapticControllerX_LedColorType

@idl.enum
class XHapticControllerX_PositionNotificationType(IntEnum):
    ABSOLUTE_COORDINATES = 0
    RELATIVE_COORDINATES = 1
    DIRECTIONAL_FORCE = 2

XHapticControllerX.PositionNotificationType = XHapticControllerX_PositionNotificationType

@idl.enum
class XHapticControllerX_NotificationStateType(IntEnum):
    NOTIFICATION_OFF = 0
    NOTIFICATION_ON = 1

XHapticControllerX.NotificationStateType = XHapticControllerX_NotificationStateType

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::ServiceIdBlock")],
    member_annotations = {
        'serviceName': [idl.bound(255)],
        'versionNumber': [idl.bound(255)],
        'controllerName': [idl.bound(255)],
        'controllerVersion': [idl.bound(255)],
    }
)
class XHapticControllerX_ServiceIdBlock:
    serviceName: str = ""
    versionNumber: str = ""
    controllerName: str = ""
    controllerVersion: str = ""

XHapticControllerX.ServiceIdBlock = XHapticControllerX_ServiceIdBlock

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::HapticControllerState")])
class XHapticControllerX_HapticControllerState:
    ledColor: XHapticControllerX.LedColorType = XHapticControllerX.LedColorType.OFF
    positionNotification: XHapticControllerX.PositionNotificationType = XHapticControllerX.PositionNotificationType.ABSOLUTE_COORDINATES
    notificationFrequency: idl.int32 = 0
    notificationState: XHapticControllerX.NotificationStateType = XHapticControllerX.NotificationStateType.NOTIFICATION_OFF
    calibrationRequired: bool = False
    faultCode: idl.int32 = 0
    shuttingDown: bool = False
    ServiceIdBlock: XHapticControllerX.ServiceIdBlock = field(default_factory = XHapticControllerX.ServiceIdBlock)

XHapticControllerX.HapticControllerState = XHapticControllerX_HapticControllerState

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::SetLedColor")])
class XHapticControllerX_SetLedColor:
    color: XHapticControllerX.LedColorType = XHapticControllerX.LedColorType.OFF

XHapticControllerX.SetLedColor = XHapticControllerX_SetLedColor

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::SetNotificationType")])
class XHapticControllerX_SetNotificationType:
    notificationType: XHapticControllerX.NotificationStateType = XHapticControllerX.NotificationStateType.NOTIFICATION_OFF

XHapticControllerX.SetNotificationType = XHapticControllerX_SetNotificationType

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::SetNotificationFrequency")])
class XHapticControllerX_SetNotificationFrequency:
    frequency: idl.int32 = 0

XHapticControllerX.SetNotificationFrequency = XHapticControllerX_SetNotificationFrequency

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::SetNotificationStatue")])
class XHapticControllerX_SetNotificationStatue:
    notificationState: XHapticControllerX.NotificationStateType = XHapticControllerX.NotificationStateType.NOTIFICATION_OFF

XHapticControllerX.SetNotificationStatue = XHapticControllerX_SetNotificationStatue

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::Shutdown")])
class XHapticControllerX_Shutdown:
    pass

XHapticControllerX.Shutdown = XHapticControllerX_Shutdown

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::Force")],
    member_annotations = {
        'elements': [idl.array([3])],
    }
)
class XHapticControllerX_Force:
    elements: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))

XHapticControllerX.Force = XHapticControllerX_Force

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::Position")],
    member_annotations = {
        'elements': [idl.array([3])],
    }
)
class XHapticControllerX_Position:
    elements: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))

XHapticControllerX.Position = XHapticControllerX_Position

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::ForceVector")],
    member_annotations = {
        'velocity': [idl.array([3])],
        'acceleration': [idl.array([3])],
    }
)
class XHapticControllerX_ForceVector:
    velocity: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))
    acceleration: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))

XHapticControllerX.ForceVector = XHapticControllerX_ForceVector

@idl.struct(
    type_annotations = [idl.type_name("XHapticControllerX::ButtonEvent")])
class XHapticControllerX_ButtonEvent:
    button1: bool = False
    button2: bool = False
    button3: bool = False
    button4: bool = False

XHapticControllerX.ButtonEvent = XHapticControllerX_ButtonEvent

com = idl.get_module("com")

com_medacuity = idl.get_module("com_medacuity")

com.medacuity = com_medacuity

com_medacuity_communication = idl.get_module("com_medacuity_communication")

com.medacuity.communication = com_medacuity_communication

@idl.enum
class com_medacuity_communication_ApplicationType(IntEnum):
    KUKA = 0
    MSP = 1
    UI_QT = 2
    UI_WPF = 3

com.medacuity.communication.ApplicationType = com_medacuity_communication_ApplicationType

@idl.enum
class com_medacuity_communication_SystemStateType(IntEnum):
    INITIALIZING = 0
    CALIBRATING = 1
    IDLE = 2
    RUNNING = 3
    PAUSED = 4
    HANDGUIDING = 5
    SAFE = 6

com.medacuity.communication.SystemStateType = com_medacuity_communication_SystemStateType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::SystemStatus")],
    member_annotations = {
        'status': [idl.key, ],
    }
)
class com_medacuity_communication_SystemStatus:
    status: com.medacuity.communication.SystemStateType = com.medacuity.communication.SystemStateType.INITIALIZING

com.medacuity.communication.SystemStatus = com_medacuity_communication_SystemStatus

@idl.enum
class com_medacuity_communication_ApplicationStateType(IntEnum):
    OFFLINE = 0
    READY = 1
    STARTING = 2
    ON = 3
    ERROR = 4
    SHUTDOWN = 5

com.medacuity.communication.ApplicationStateType = com_medacuity_communication_ApplicationStateType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::ApplicationState")],
    member_annotations = {
        'application': [idl.key, ],
    }
)
class com_medacuity_communication_ApplicationState:
    application: com.medacuity.communication.ApplicationType = com.medacuity.communication.ApplicationType.KUKA
    state: com.medacuity.communication.ApplicationStateType = com.medacuity.communication.ApplicationStateType.OFFLINE

com.medacuity.communication.ApplicationState = com_medacuity_communication_ApplicationState

@idl.enum
class com_medacuity_communication_DeviceType(IntEnum):
    ROBOT = 0
    MSP = 1
    UI_QT = 2
    UI_WPF = 3

com.medacuity.communication.DeviceType = com_medacuity_communication_DeviceType

@idl.enum
class com_medacuity_communication_DeviceStatusType(IntEnum):
    OFFLINE = 0
    ON = 1
    PAUSED = 2
    OFF = 3
    ERROR = 4
    STARTING = 5
    READY = 6

com.medacuity.communication.DeviceStatusType = com_medacuity_communication_DeviceStatusType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::DeviceStatus")],
    member_annotations = {
        'device': [idl.key, ],
    }
)
class com_medacuity_communication_DeviceStatus:
    device: com.medacuity.communication.DeviceType = com.medacuity.communication.DeviceType.ROBOT
    status: com.medacuity.communication.DeviceStatusType = com.medacuity.communication.DeviceStatusType.OFFLINE

com.medacuity.communication.DeviceStatus = com_medacuity_communication_DeviceStatus

com_medacuity_communication_MAX_CATEGORY_LENGTH = 512

com.medacuity.communication.MAX_CATEGORY_LENGTH = com_medacuity_communication_MAX_CATEGORY_LENGTH

com_medacuity_communication_MAX_LOG_MESSAGE_LENGTH = 4096

com.medacuity.communication.MAX_LOG_MESSAGE_LENGTH = com_medacuity_communication_MAX_LOG_MESSAGE_LENGTH

@idl.enum
class com_medacuity_communication_LogSeverity(IntEnum):
    DEBUG = 0
    INFO = 1
    WARN = 2
    ERROR = 3
    MAX_LOG_LEVELS = 4

com.medacuity.communication.LogSeverity = com_medacuity_communication_LogSeverity

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::LogMessage")],
    member_annotations = {
        'source': [idl.key, ],
        'category': [idl.bound(com.medacuity.communication.MAX_CATEGORY_LENGTH)],
        'message': [idl.bound(com.medacuity.communication.MAX_LOG_MESSAGE_LENGTH)],
    }
)
class com_medacuity_communication_LogMessage:
    source: com.medacuity.communication.DeviceType = com.medacuity.communication.DeviceType.ROBOT
    status: com.medacuity.communication.LogSeverity = com.medacuity.communication.LogSeverity.DEBUG
    category: str = ""
    message: str = ""

com.medacuity.communication.LogMessage = com_medacuity_communication_LogMessage

@idl.enum
class com_medacuity_communication_DeviceCommandType(IntEnum):
    START = 0
    STOP = 1
    PAUSE = 2
    RESUME = 3

com.medacuity.communication.DeviceCommandType = com_medacuity_communication_DeviceCommandType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::DeviceCommand")],
    member_annotations = {
        'device': [idl.key, ],
    }
)
class com_medacuity_communication_DeviceCommand:
    device: com.medacuity.communication.DeviceType = com.medacuity.communication.DeviceType.ROBOT
    device_command: com.medacuity.communication.DeviceCommandType = com.medacuity.communication.DeviceCommandType.START

com.medacuity.communication.DeviceCommand = com_medacuity_communication_DeviceCommand

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::CurrentArmPosition")])
class com_medacuity_communication_CurrentArmPosition:
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    a: float = 0.0
    b: float = 0.0
    c: float = 0.0
    gripper: idl.int32 = 0

com.medacuity.communication.CurrentArmPosition = com_medacuity_communication_CurrentArmPosition

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::CurrentJointPosition")],
    member_annotations = {
        'angle': [idl.bound(7)],
    }
)
class com_medacuity_communication_CurrentJointPosition:
    angle: Sequence[float] = field(default_factory = idl.array_factory(float))

com.medacuity.communication.CurrentJointPosition = com_medacuity_communication_CurrentJointPosition

@idl.enum
class com_medacuity_communication_ModeType(IntEnum):
    CARTESIAN = 0

com.medacuity.communication.ModeType = com_medacuity_communication_ModeType

@idl.enum
class com_medacuity_communication_MspCommandType(IntEnum):
    SET_MODE = 0
    GET_MODE = 1
    PAUSE = 2
    CONTINUE = 3
    STOP = 4
    GET_SCRIPTS = 5
    RUN_SCRIPT = 6
    GET_POSES = 7
    STRIKE_A_POSE = 8
    RUN_BRAKE_TEST = 9
    CLEAR_ALERT = 10
    SET_ESTOP = 11
    CLEAR_ESTOP = 12
    ACK_ESTOP = 13

com.medacuity.communication.MspCommandType = com_medacuity_communication_MspCommandType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::MspCommand")],
    member_annotations = {
        'command': [idl.key, ],
        'script_name': [idl.bound(255)],
    }
)
class com_medacuity_communication_MspCommand:
    command: com.medacuity.communication.MspCommandType = com.medacuity.communication.MspCommandType.SET_MODE
    mode: Optional[com.medacuity.communication.ModeType] = None
    script_name: Optional[str] = None

com.medacuity.communication.MspCommand = com_medacuity_communication_MspCommand

@idl.enum
class com_medacuity_communication_MspStateType(IntEnum):
    IDLE = 0
    CARTESIAN_MODE = 1
    PAUSED_CARTESIAN_MODE = 2
    RUNNING_SCRIPT = 3
    PAUSED_SCRIPT = 4
    RUNNING_BRAKE_TEST = 5
    PAUSED_BRAKE_TEST = 6
    HW_ESTOP_SET = 7
    SW_ESTOP_SET = 8
    ESTOP_CLEARED = 9

com.medacuity.communication.MspStateType = com_medacuity_communication_MspStateType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::MspState")],
    member_annotations = {
        'state': [idl.key, ],
    }
)
class com_medacuity_communication_MspState:
    state: com.medacuity.communication.MspStateType = com.medacuity.communication.MspStateType.IDLE

com.medacuity.communication.MspState = com_medacuity_communication_MspState

@idl.enum
class com_medacuity_communication_RobotStateType(IntEnum):
    STOPPED = 0
    MOVING = 1
    COLLISION = 2

com.medacuity.communication.RobotStateType = com_medacuity_communication_RobotStateType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::RobotState")],
    member_annotations = {
        'state': [idl.key, ],
    }
)
class com_medacuity_communication_RobotState:
    state: com.medacuity.communication.RobotStateType = com.medacuity.communication.RobotStateType.STOPPED

com.medacuity.communication.RobotState = com_medacuity_communication_RobotState

@idl.enum
class com_medacuity_communication_ItemType(IntEnum):
    SCRIPT = 0
    POSE = 1

com.medacuity.communication.ItemType = com_medacuity_communication_ItemType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::QueryItems")],
    member_annotations = {
        'item_type': [idl.key, ],
    }
)
class com_medacuity_communication_QueryItems:
    item_type: com.medacuity.communication.ItemType = com.medacuity.communication.ItemType.SCRIPT

com.medacuity.communication.QueryItems = com_medacuity_communication_QueryItems

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::ItemList")],
    member_annotations = {
        'item_type': [idl.key, ],
        'items': [idl.bound(100), idl.element_annotations([idl.bound(255)])],
    }
)
class com_medacuity_communication_ItemList:
    item_type: com.medacuity.communication.ItemType = com.medacuity.communication.ItemType.SCRIPT
    items: Sequence[str] = field(default_factory = list)

com.medacuity.communication.ItemList = com_medacuity_communication_ItemList

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::MotionCommand")],
    member_annotations = {
        'direction': [idl.bound(3)],
        'orientation': [idl.bound(3)],
    }
)
class com_medacuity_communication_MotionCommand:
    direction: Sequence[float] = field(default_factory = idl.array_factory(float))
    orientation: Sequence[float] = field(default_factory = idl.array_factory(float))
    velocity: float = 0.0
    gripper: float = 0.0

com.medacuity.communication.MotionCommand = com_medacuity_communication_MotionCommand

@idl.enum
class com_medacuity_communication_NavigationPageType(IntEnum):
    SPLASH_SCREEN = 0
    INITIALIZATION = 1
    KEY_BINDING = 2
    MODE_SELECTION = 3
    OPTIONS = 4
    PROCEDURE = 5
    BRAKE_TEST = 6
    STORED_POSES = 7
    STORED_SCRIPTS = 8

com.medacuity.communication.NavigationPageType = com_medacuity_communication_NavigationPageType

@idl.struct(
    type_annotations = [idl.type_name("com::medacuity::communication::UINavigation")],
    member_annotations = {
        'device': [idl.key, ],
    }
)
class com_medacuity_communication_UINavigation:
    device: com.medacuity.communication.DeviceType = com.medacuity.communication.DeviceType.ROBOT
    page: com.medacuity.communication.NavigationPageType = com.medacuity.communication.NavigationPageType.SPLASH_SCREEN

com.medacuity.communication.UINavigation = com_medacuity_communication_UINavigation
