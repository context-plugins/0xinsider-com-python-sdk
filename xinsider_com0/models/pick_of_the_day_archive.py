from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pick_of_the_day_archive_day import PickOfTheDayArchiveDay, PickOfTheDayArchiveDayDict
from .pick_of_the_day_archive_entry import PickOfTheDayArchiveEntry, PickOfTheDayArchiveEntryDict
from .pick_of_the_day_hit_rate import PickOfTheDayHitRate, PickOfTheDayHitRateDict


class PickOfTheDayArchive(SdkBaseModel):
    picks: list[PickOfTheDayArchiveEntry]
    """Published Pick of the Day selections that have not been withdrawn, newest first by pick_date and then pick_rank
    within each product day. Withdrawn rows stay excluded after settlement."""

    days: list[PickOfTheDayArchiveDay]
    """One entry per product day that has a published pick included in the archive, newest first, in the same order as
    picks. Each carries that day's net units, accumulated in the same backend pass and behind the same visibility gate
    as hit_rate.unit_score, so both cover the same population of picks. Re-adding the day totals reproduces
    hit_rate.unit_score to display precision rather than bit-for-bit, since that re-associates the floating-point
    sum."""

    hit_rate: PickOfTheDayHitRate


class PickOfTheDayArchiveDict(TypedDict):
    picks: list[PickOfTheDayArchiveEntryDict]
    days: list[PickOfTheDayArchiveDayDict]
    hit_rate: PickOfTheDayHitRateDict
