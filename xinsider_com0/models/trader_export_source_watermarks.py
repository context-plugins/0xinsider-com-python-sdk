from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .trader_export_category_watermark import TraderExportCategoryWatermark, TraderExportCategoryWatermarkDict
from .trader_export_pnl_watermark import TraderExportPnlWatermark, TraderExportPnlWatermarkDict
from .trader_export_position_watermark import TraderExportPositionWatermark, TraderExportPositionWatermarkDict
from .trader_export_trade_watermark import TraderExportTradeWatermark, TraderExportTradeWatermarkDict


class TraderExportSourceWatermarks(SdkBaseModel):
    positions: TraderExportPositionWatermark
    pnl: TraderExportPnlWatermark
    categories: TraderExportCategoryWatermark
    trades: TraderExportTradeWatermark


class TraderExportSourceWatermarksDict(TypedDict):
    positions: TraderExportPositionWatermarkDict
    pnl: TraderExportPnlWatermarkDict
    categories: TraderExportCategoryWatermarkDict
    trades: TraderExportTradeWatermarkDict
