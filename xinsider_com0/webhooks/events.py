from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ..core import Unknown, WebhookRequest, decode_json
from ..models.export_job_cancelled_request import ExportJobCancelledRequest
from ..models.export_job_expired_request import ExportJobExpiredRequest
from ..models.export_job_failed_request import ExportJobFailedRequest
from ..models.export_job_ready_request import ExportJobReadyRequest
from ..models.insider_radar_flag_raised_request import InsiderRadarFlagRaisedRequest
from ..models.large_positions_updated_request import LargePositionsUpdatedRequest
from ..models.large_trade_inserted_v2_request import LargeTradeInsertedV2Request
from ..models.large_trades_inserted_request import LargeTradesInsertedRequest
from ..models.live_sports_updated_request import LiveSportsUpdatedRequest
from ..models.sharp_money_flow_detected_request import SharpMoneyFlowDetectedRequest
from ..models.smart_money_flow_detected_request import SmartMoneyFlowDetectedRequest
from ..models.suspicious_trade_flagged_request import SuspiciousTradeFlaggedRequest
from ..models.trader_synced_request import TraderSyncedRequest
from ..models.wallet_grade_changed_request import WalletGradeChangedRequest
from ..models.whale_trader_synced_request import WhaleTraderSyncedRequest
from ..models.whale_trades_inserted_request import WhaleTradesInsertedRequest

XinsiderCom0EventPayload: TypeAlias = Annotated[
    (
        LargeTradeInsertedV2Request
        | LargeTradesInsertedRequest
        | WhaleTradesInsertedRequest
        | LiveSportsUpdatedRequest
        | TraderSyncedRequest
        | WhaleTraderSyncedRequest
        | LargePositionsUpdatedRequest
        | WalletGradeChangedRequest
        | SuspiciousTradeFlaggedRequest
        | InsiderRadarFlagRaisedRequest
        | SharpMoneyFlowDetectedRequest
        | SmartMoneyFlowDetectedRequest
        | ExportJobReadyRequest
        | ExportJobFailedRequest
        | ExportJobExpiredRequest
        | ExportJobCancelledRequest
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]


def parse_webhook_event(request: WebhookRequest) -> XinsiderCom0EventPayload:
    return decode_json[XinsiderCom0EventPayload](request.body)
