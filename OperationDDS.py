
# WARNING: THIS FILE IS AUTO-GENERATED. DO NOT MODIFY.

# This file was generated from OperationDDS.idl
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


HapticController = idl.get_module("HapticController")

@idl.enum
class HapticController_LedColorType(IntEnum):
    OFF = 0
    RED = 1
    BLUE = 2
    GREEN = 3

HapticController.LedColorType = HapticController_LedColorType

@idl.enum
class HapticController_PositionNotificationType(IntEnum):
    ABSOLUTE_COORDINATES = 0
    RELATIVE_COORDINATES = 1
    DIRECTIONAL_FORCE = 2

HapticController.PositionNotificationType = HapticController_PositionNotificationType

@idl.enum
class HapticController_NotificationStateType(IntEnum):
    NOTIFICATION_OFF = 0
    NOTIFICATION_ON = 1

HapticController.NotificationStateType = HapticController_NotificationStateType

@idl.struct(
    type_annotations = [idl.type_name("HapticController::ServiceIdBlock")],
    member_annotations = {
        'serviceName': [idl.bound(255)],
        'versionNumber': [idl.bound(255)],
        'controllerName': [idl.bound(255)],
        'controllerVersion': [idl.bound(255)],
    }
)
class HapticController_ServiceIdBlock:
    serviceName: str = ""
    versionNumber: str = ""
    controllerName: str = ""
    controllerVersion: str = ""

HapticController.ServiceIdBlock = HapticController_ServiceIdBlock

@idl.struct(
    type_annotations = [idl.type_name("HapticController::HapticControllerState")])
class HapticController_HapticControllerState:
    ledColor: HapticController.LedColorType = HapticController.LedColorType.OFF
    positionNotification: HapticController.PositionNotificationType = HapticController.PositionNotificationType.ABSOLUTE_COORDINATES
    notificationFrequency: idl.int32 = 0
    notificationState: HapticController.NotificationStateType = HapticController.NotificationStateType.NOTIFICATION_OFF
    calibrationRequired: bool = False
    faultCode: idl.int32 = 0
    shuttingDown: bool = False
    ServiceIdBlock: HapticController.ServiceIdBlock = field(default_factory = HapticController.ServiceIdBlock)

HapticController.HapticControllerState = HapticController_HapticControllerState

@idl.struct(
    type_annotations = [idl.type_name("HapticController::SetLedColor")])
class HapticController_SetLedColor:
    color: HapticController.LedColorType = HapticController.LedColorType.OFF

HapticController.SetLedColor = HapticController_SetLedColor

@idl.struct(
    type_annotations = [idl.type_name("HapticController::SetNotificationType")])
class HapticController_SetNotificationType:
    notificationType: HapticController.NotificationStateType = HapticController.NotificationStateType.NOTIFICATION_OFF

HapticController.SetNotificationType = HapticController_SetNotificationType

@idl.struct(
    type_annotations = [idl.type_name("HapticController::SetNotificationFrequency")])
class HapticController_SetNotificationFrequency:
    frequency: idl.int32 = 0

HapticController.SetNotificationFrequency = HapticController_SetNotificationFrequency

@idl.struct(
    type_annotations = [idl.type_name("HapticController::SetNotificationStatue")])
class HapticController_SetNotificationStatue:
    notificationState: HapticController.NotificationStateType = HapticController.NotificationStateType.NOTIFICATION_OFF

HapticController.SetNotificationStatue = HapticController_SetNotificationStatue

@idl.struct(
    type_annotations = [idl.type_name("HapticController::Shutdown")])
class HapticController_Shutdown:
    pass

HapticController.Shutdown = HapticController_Shutdown

@idl.struct(
    type_annotations = [idl.type_name("HapticController::Force")],
    member_annotations = {
        'elements': [idl.array([3])],
    }
)
class HapticController_Force:
    elements: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))

HapticController.Force = HapticController_Force

@idl.struct(
    type_annotations = [idl.type_name("HapticController::Position")],
    member_annotations = {
        'elements': [idl.array([3])],
    }
)
class HapticController_Position:
    elements: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))

HapticController.Position = HapticController_Position

@idl.struct(
    type_annotations = [idl.type_name("HapticController::ForceVector")],
    member_annotations = {
        'velocity': [idl.array([3])],
        'acceleration': [idl.array([3])],
    }
)
class HapticController_ForceVector:
    velocity: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))
    acceleration: Sequence[float] = field(default_factory = idl.array_factory(float, [3]))

HapticController.ForceVector = HapticController_ForceVector

@idl.struct(
    type_annotations = [idl.type_name("HapticController::ButtonEvent")])
class HapticController_ButtonEvent:
    button1: bool = False
    button2: bool = False
    button3: bool = False
    button4: bool = False

HapticController.ButtonEvent = HapticController_ButtonEvent

@idl.struct(
    type_annotations = [idl.type_name("HapticController::MotionCommand")],
    member_annotations = {
        'direction': [idl.bound(3)],
        'orientation': [idl.bound(3)],
    }
)
class HapticController_MotionCommand:
    direction: Sequence[float] = field(default_factory = idl.array_factory(float))
    orientation: Sequence[float] = field(default_factory = idl.array_factory(float))
    velocity: float = 0.0
    gripper: float = 0.0

HapticController.MotionCommand = HapticController_MotionCommand
