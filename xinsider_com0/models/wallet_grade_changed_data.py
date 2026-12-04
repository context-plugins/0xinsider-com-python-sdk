from __future__ import annotations

from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel
from .enums.direction0_xinsider_com_webhooks_api import Direction0XinsiderComWebhooksApiOrStr
from .enums.new_grade import NewGradeOrStr
from .enums.old_grade import OldGradeOrStr


class WalletGradeChangedData(SdkBaseModel):
    """``wallet_grade_changed`` data (Pro and Max): a tracked wallet's grade moved on a re-grade."""

    wallet: str
    """Lowercased proxy wallet address."""

    trader_id: int
    """0xinsider's numeric id for the wallet."""

    old_grade: OldGradeOrStr
    """The grade before the move. Never equal to ``new_grade``."""

    new_grade: NewGradeOrStr
    direction: Direction0XinsiderComWebhooksApiOrStr
    """``upgrade`` when ``new_grade`` is better than ``old_grade``, else ``downgrade``."""

    skill_index: float
    """Cohort skill index that drove the grade, 0 to 1."""

    final_score: float
    """Final 0 to 100 score banded into the new grade."""

    date: Date
    """The ranking date of the re-grade."""


class WalletGradeChangedDataDict(TypedDict):
    wallet: str
    trader_id: int
    old_grade: OldGradeOrStr
    new_grade: NewGradeOrStr
    direction: Direction0XinsiderComWebhooksApiOrStr
    skill_index: float
    final_score: float
    date: Date
