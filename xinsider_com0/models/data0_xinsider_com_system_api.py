from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status0_xinsider_com_system_api import Status0XinsiderComSystemApiOrStr
from .subsystems import Subsystems, SubsystemsDict


class Data0XinsiderComSystemApi(SdkBaseModel):
    status: Status0XinsiderComSystemApiOrStr
    db: bool
    cache: bool
    subsystems: Subsystems


class Data0XinsiderComSystemApiDict(TypedDict):
    status: Status0XinsiderComSystemApiOrStr
    db: bool
    cache: bool
    subsystems: SubsystemsDict
