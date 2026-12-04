from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .completeness import Completeness, CompletenessDict
from .replay import Replay, ReplayDict
from .retention import Retention, RetentionDict


class EventReplayMeta(SdkBaseModel):
    request_id: str
    """Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    accounting row and its log lines."""

    cached: bool
    cache_age_s: Optional[int] = UNSET
    cost: int
    """Advisory request weight (relative compute cost). 1 for simple reads; higher for heavier endpoints. Not a
    credit/price."""

    replay: Replay
    retention: Retention
    completeness: Completeness


class EventReplayMetaDict(TypedDict):
    request_id: str
    cached: bool
    cache_age_s: NotRequired[int]
    cost: int
    replay: ReplayDict
    retention: RetentionDict
    completeness: CompletenessDict
