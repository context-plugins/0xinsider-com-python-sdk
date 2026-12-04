from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .category_skill_status_counts import CategorySkillStatusCounts, CategorySkillStatusCountsDict
from .enums.category_skill_platform import CategorySkillPlatformOrStr
from .enums.category_skill_scope import CategorySkillScopeOrStr
from .enums.category_skill_source import CategorySkillSourceOrStr
from .enums.category_skill_source_coverage import CategorySkillSourceCoverageOrStr
from .enums.directional_source import DirectionalSourceOrStr
from .enums.ranking_source import RankingSourceOrStr


class ResponseMeta(SdkBaseModel):
    request_id: str
    """Unique request ID (req_ prefix). The same value as the X-Request-Id response header, the request's usage
    accounting row and its log lines."""

    cached: bool
    cache_age_s: Optional[int] = UNSET
    """Cache age in seconds. Omitted when the response was not cached, and also when it was cached but its age cannot be
    established (an entry stored before its cache carried a computed instant). Never a placeholder: an unknown age is
    reported as no value rather than as the cache TTL."""

    cost: int
    """Advisory request weight (relative compute cost). 1 for simple reads; higher for heavier endpoints. Not a
    credit/price."""

    ranking_generation: Optional[int] = UNSET
    """Committed PostgreSQL-owned leaderboard generation for the returned rows and cursor. Present on GET
    /api/v1/leaderboard; omitted on endpoints that do not read this ranking."""

    ranking_as_of: Optional[RFC3339DateTime] = UNSET
    """Authoritative RFC3339 timestamp from cache_generations.updated_at for ranking_generation. It is read in the same
    repeatable-read snapshot as the leaderboard rows and is not request time, cache write time, or row insertion
    order."""

    directional_source: Optional[DirectionalSourceOrStr] = UNSET
    """Directional evidence provenance for Edge Hunter signals collections. The default board carries this provenance in
    data.directional_source and omits this optional meta field."""

    ranking_source: Optional[RankingSourceOrStr] = UNSET
    """Ranking evidence provenance for Edge Hunter signals collections. The default board carries this clock/provenance
    in data.ranking_source and omits this optional meta field."""

    category_skill_source: Optional[CategorySkillSourceOrStr] = UNSET
    """Whole filtered snapshot category-evidence status before pagination. Operational live always remains partial
    source coverage."""

    category_skill_model_version: Optional[str] = UNSET
    category_skill_taxonomy_version: Optional[str] = UNSET
    category_skill_platform: Optional[CategorySkillPlatformOrStr] = UNSET
    category_skill_scope: Optional[CategorySkillScopeOrStr] = UNSET
    category_skill_source_coverage: Optional[CategorySkillSourceCoverageOrStr] = UNSET
    category_skill_observation_started_at: Optional[RFC3339DateTime] = UNSET
    category_skill_model_operationally_degraded: Optional[bool] = UNSET
    """Whole-model operational readiness captured with the category model snapshot. Present on category-enriched
    responses even when the filtered signal list is empty. When true, category_skill_source is degraded and Edge Hunter
    signals uses the shorter degraded cache TTL."""

    category_skill_status_counts: Optional[CategorySkillStatusCounts] = UNSET
    category_skill_base_payload_hash: Optional[str] = UNSET
    """SHA-256 of the funded signal membership/order/rank/cursor vector immediately before category-skill enrichment.
    Edge Hunter signals view only."""

    category_skill_enriched_base_payload_hash: Optional[str] = UNSET
    """Independent SHA-256 recomputation over the same base fields immediately after category-skill enrichment. Equality
    with category_skill_base_payload_hash proves category-skill enrichment did not change funded inputs. Edge Hunter
    signals view only."""


class ResponseMetaDict(TypedDict):
    request_id: str
    cached: bool
    cache_age_s: NotRequired[int]
    cost: int
    ranking_generation: NotRequired[int]
    ranking_as_of: NotRequired[RFC3339DateTime]
    directional_source: NotRequired[DirectionalSourceOrStr]
    ranking_source: NotRequired[RankingSourceOrStr]
    category_skill_source: NotRequired[CategorySkillSourceOrStr]
    category_skill_model_version: NotRequired[str]
    category_skill_taxonomy_version: NotRequired[str]
    category_skill_platform: NotRequired[CategorySkillPlatformOrStr]
    category_skill_scope: NotRequired[CategorySkillScopeOrStr]
    category_skill_source_coverage: NotRequired[CategorySkillSourceCoverageOrStr]
    category_skill_observation_started_at: NotRequired[RFC3339DateTime]
    category_skill_model_operationally_degraded: NotRequired[bool]
    category_skill_status_counts: NotRequired[CategorySkillStatusCountsDict]
    category_skill_base_payload_hash: NotRequired[str]
    category_skill_enriched_base_payload_hash: NotRequired[str]
