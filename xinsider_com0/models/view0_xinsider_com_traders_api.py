from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import Date, SdkBaseModel
from .anchor import Anchor, AnchorDict
from .enums.section import SectionOrStr


class View0XinsiderComTradersApi(SdkBaseModel):
    """Representation parameters applied to this body. Present only when the request sent ``from``, ``to`` or
    ``sections``; omitted otherwise, which is what keeps a no-parameter response identical to the one this route served
    before the parameters existed."""

    model_config = ConfigDict(extra="forbid")

    from_: Date | None = Field(alias="from")
    """Inclusive UTC lower bound applied to the daily series; null when the request left the series unbounded below."""

    to: Date | None
    """Inclusive UTC upper bound applied to the daily series; null when the request left the series unbounded above."""

    sections: list[SectionOrStr]
    """Sections this body carries, in the order the object publishes them, whatever order the query listed."""

    entries_total: int
    """Points in the full stored daily series, before the window. Compare with entries_in_window to tell a clipped chart
    from a wallet that really has that many days."""

    entries_in_window: int
    """Points of the daily series inside the window. Equal to entries_total when no bound narrowed it, and reported
    whether or not entries was among the requested sections."""

    anchor: Anchor | None
    """The last daily point strictly before ``from``: the cumulative baseline the window was cut away from. null when
    the request set no lower bound, or when the window starts at or before the first stored point and the slice already
    begins at the start of the history. Cumulative values in ``entries`` and ``drawdown`` are never rebased to the
    window, so this is the figure to subtract for a window-relative change."""


class View0XinsiderComTradersApiDict(TypedDict):
    from_: Date | None
    to: Date | None
    sections: list[SectionOrStr]
    entries_total: int
    entries_in_window: int
    anchor: AnchorDict | None
