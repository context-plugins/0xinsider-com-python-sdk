from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WebhookEventType(str, Enum):
    LARGE_TRADE_INSERTED_V2 = "large_trade_inserted_v2"
    LARGE_TRADES_INSERTED = "large_trades_inserted"
    WHALE_TRADES_INSERTED = "whale_trades_inserted"
    LIVE_SPORTS_UPDATED = "live_sports_updated"
    TRADER_SYNCED = "trader_synced"
    WHALE_TRADER_SYNCED = "whale_trader_synced"
    LARGE_POSITIONS_UPDATED = "large_positions_updated"
    WALLET_GRADE_CHANGED = "wallet_grade_changed"
    SUSPICIOUS_TRADE_FLAGGED = "suspicious_trade_flagged"
    INSIDER_RADAR_FLAG_RAISED = "insider_radar_flag_raised"
    SHARP_MONEY_FLOW_DETECTED = "sharp_money_flow_detected"
    SMART_MONEY_FLOW_DETECTED = "smart_money_flow_detected"
    EXPORT_JOB_READY = "export_job_ready"
    EXPORT_JOB_FAILED = "export_job_failed"
    EXPORT_JOB_EXPIRED = "export_job_expired"
    EXPORT_JOB_CANCELLED = "export_job_cancelled"

    __str__ = str.__str__


WebhookEventTypeOrStr: TypeAlias = Annotated[WebhookEventType | str, open_enum_validator(WebhookEventType)]
