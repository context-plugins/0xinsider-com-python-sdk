from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .edge_hunter_ranked_signal import EdgeHunterRankedSignal, EdgeHunterRankedSignalDict
from .edge_hunter_selection_variant_kmgtju import EdgeHunterSelectionVariantKmgtju, EdgeHunterSelectionVariantKmgtjuDict
from .response_meta import ResponseMeta, ResponseMetaDict


class EdgeHunterSignalsResponse(SdkBaseModel):
    """Full Edge Hunter signals list envelope. The view literal distinguishes advanced collections, including empty
    pages."""

    object_: Literal["list"] = Field(default="list", alias="object")
    view: Literal["signals"] = "signals"
    data: list[EdgeHunterRankedSignal]
    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    meta: ResponseMeta
    selection: Optional[EdgeHunterSelectionVariantKmgtju] = UNSET
    """Normalized axes requested with a selector or category; omitted on an unselected default read."""


class EdgeHunterSignalsResponseDict(TypedDict):
    object_: Literal["list"]
    view: Literal["signals"]
    data: list[EdgeHunterRankedSignalDict]
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    meta: ResponseMetaDict
    selection: NotRequired[EdgeHunterSelectionVariantKmgtjuDict]
