from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.competitors import CompetitorsOrStr
from .enums.schedule import ScheduleOrStr
from .enums.scores import ScoresOrStr


class GameCoverage(SdkBaseModel):
    """What this game's read actually supplied, so a client branches on coverage instead of on a missing key."""

    scores: ScoresOrStr
    """available when a live-score frame supplied this game's scores."""

    competitors: CompetitorsOrStr
    """provider_ids when every side carries a provider id, labels when only the provider's names identify them,
    unavailable when neither exists. Do not join on names when this reads labels."""

    schedule: ScheduleOrStr
    """available when the provider supplied a kickoff."""


class GameCoverageDict(TypedDict):
    scores: ScoresOrStr
    competitors: CompetitorsOrStr
    schedule: ScheduleOrStr
