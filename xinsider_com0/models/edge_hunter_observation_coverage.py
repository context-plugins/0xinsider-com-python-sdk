from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EdgeHunterObservationCoverage(SdkBaseModel):
    """Measured coverage of the frozen canonical observation generation and this requested page. For sports and esports
    reads, the first four counts remain global through category, cohort and all selectors; with admission=most_held_48h
    they count that selection's generation, where every wider_holder candidate it did not take is capacity_limited. They
    are neither a census of all provider markets nor a count of successfully evaluated holders. Selected and returned
    counts describe the requested projection. An unmappable legacy category synthesizes a zero-work empty generation
    with all six counts zero and no degradation reasons; it does not read the all-sports cache."""

    input_markets: int
    """Sum of canonical source-generation funnel input across all sports, before category, cohort or selector
    projection."""

    capacity_limited_markets: int
    """Canonical source-generation input assigned capacity_limited. These markets were intentionally outside the bounded
    holder-work admission and are not missing emitted rows. It includes the admitted pregame wider_holder markets of any
    sport no request named in the last 30 minutes, whose holders the generation did not read."""

    emitted_observations: int
    """All wider_holder and in_play observations emitted in the canonical source generation, before cohort, category or
    selector projection. Emerging pile is an overlapping projection and does not add source emissions."""

    incomplete_holder_markets: int
    """Canonical source-generation markets whose attempted holder scan did not establish complete coverage, including
    incomplete scans that did not emit an observation. Collection reads one 100-row page per token, so a market with
    more holders on a token counts here by design; this count does not by itself degrade the generation."""

    selected_observations: int
    """Observations matching the requested cohort, category, selectors and applicable pinned projection cutoff before
    pagination."""

    returned_observations: int
    """Observation rows on this page; equals data.length."""


class EdgeHunterObservationCoverageDict(TypedDict):
    input_markets: int
    capacity_limited_markets: int
    emitted_observations: int
    incomplete_holder_markets: int
    selected_observations: int
    returned_observations: int
