from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.tour_tennis_ranking import TourTennisRankingOrStr


class TennisRanking(SdkBaseModel):
    """A provider-reported ATP/WTA singles rank with independent retrieval and expiry clocks. API-Tennis provides no
    ranking publication date. Retrieval time does not establish when the tour published the ranking."""

    model_config = ConfigDict(extra="forbid")

    rank: int
    """Provider-reported singles rank."""

    tour: TourTennisRankingOrStr
    """The player ranking tour."""

    source: Literal["api_tennis"] = "api_tennis"
    """The standings provider."""

    observed_at: RFC3339DateTime
    """Successful snapshot retrieval time in UTC, not ranking publication date."""

    expires_at: RFC3339DateTime
    """UTC deadline after which clients must hide this rank, including when an older game or pick response remains
    cached."""


class TennisRankingDict(TypedDict):
    rank: int
    tour: TourTennisRankingOrStr
    source: Literal["api_tennis"]
    observed_at: RFC3339DateTime
    expires_at: RFC3339DateTime
