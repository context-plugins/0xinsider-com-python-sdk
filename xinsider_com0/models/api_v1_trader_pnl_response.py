from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .trader_pnl import TraderPnl, TraderPnlDict


class ApiV1TraderPnlResponse(SdkBaseModel):
    object_: Literal["trader_pnl"] = Field(default="trader_pnl", alias="object")
    data: TraderPnl
    """A trader's sports and esports daily P&L object. ``id``, ``freshness_at``, ``series_status`` and ``realized`` are
    always present. The five sections -- ``entries``, ``stats``, ``monthly``, ``year_totals``, ``drawdown`` -- are
    present unless the request's ``sections`` parameter excluded them, so a request that sends no ``sections`` always
    carries all five. An excluded section is absent from the object, never null and never an empty array. While
    ``series_status`` is ``pending`` the sections are empty and never mean zero."""

    meta: ResponseMeta


class ApiV1TraderPnlResponseDict(TypedDict):
    object_: Literal["trader_pnl"]
    data: TraderPnlDict
    meta: ResponseMetaDict
