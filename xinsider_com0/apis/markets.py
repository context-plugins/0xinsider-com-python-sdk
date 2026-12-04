from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    async_text_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    text_decoder,
    unwrap,
)
from ..errors.batch_get_market_flow_error import BatchGetMarketFlowErrorBody, batch_get_market_flow_error_mapper
from ..errors.batch_get_market_intel_error import BatchGetMarketIntelErrorBody, batch_get_market_intel_error_mapper
from ..errors.explore_markets_error import ExploreMarketsErrorBody, explore_markets_error_mapper
from ..errors.get_edge_hunter_error import GetEdgeHunterErrorBody, get_edge_hunter_error_mapper
from ..errors.get_market_candles_error import GetMarketCandlesErrorBody, get_market_candles_error_mapper
from ..errors.get_market_context_markdown_error import (
    GetMarketContextMarkdownErrorBody,
    get_market_context_markdown_error_mapper,
)
from ..errors.get_market_flow_error import GetMarketFlowErrorBody, get_market_flow_error_mapper
from ..errors.get_market_holders_error import GetMarketHoldersErrorBody, get_market_holders_error_mapper
from ..errors.get_market_intel_error import GetMarketIntelErrorBody, get_market_intel_error_mapper
from ..errors.get_market_snapshot_error import GetMarketSnapshotErrorBody, get_market_snapshot_error_mapper
from ..errors.list_pre_game_side_observations_error import (
    ListPreGameSideObservationsErrorBody,
    list_pre_game_side_observations_error_mapper,
)
from ..errors.list_pre_game_sides_error import ListPreGameSidesErrorBody, list_pre_game_sides_error_mapper
from ..errors.list_sharp_money_flows_error import ListSharpMoneyFlowsErrorBody, list_sharp_money_flows_error_mapper
from ..errors.list_smart_money_flows_error import ListSmartMoneyFlowsErrorBody, list_smart_money_flows_error_mapper
from ..errors.list_sports_edge_observations_error import (
    ListSportsEdgeObservationsErrorBody,
    list_sports_edge_observations_error_mapper,
)
from ..errors.list_sports_edge_signals_error import (
    ListSportsEdgeSignalsErrorBody,
    list_sports_edge_signals_error_mapper,
)
from ..errors.search_markets_error import SearchMarketsErrorBody, search_markets_error_mapper
from ..models.api_v1_market_candles_response import ApiV1MarketCandlesResponse
from ..models.api_v1_market_flow_response import ApiV1MarketFlowResponse
from ..models.api_v1_market_holders_response import ApiV1MarketHoldersResponse
from ..models.api_v1_market_intel_response import ApiV1MarketIntelResponse
from ..models.api_v1_market_snapshot_response import ApiV1MarketSnapshotResponse
from ..models.api_v1_markets_explore_response import ApiV1MarketsExploreResponse
from ..models.api_v1_markets_flow_batch_request import ApiV1MarketsFlowBatchRequest, ApiV1MarketsFlowBatchRequestDict
from ..models.api_v1_markets_flow_batch_response import ApiV1MarketsFlowBatchResponse
from ..models.api_v1_markets_intel_batch_request import ApiV1MarketsIntelBatchRequest, ApiV1MarketsIntelBatchRequestDict
from ..models.api_v1_markets_intel_batch_response import ApiV1MarketsIntelBatchResponse
from ..models.api_v1_markets_search_response import ApiV1MarketsSearchResponse
from ..models.api_v1_markets_sharp_money_flows_response import ApiV1MarketsSharpMoneyFlowsResponse
from ..models.api_v1_markets_smart_money_flows_response import ApiV1MarketsSmartMoneyFlowsResponse
from ..models.enums.admission_get_edge_hunter import AdmissionGetEdgeHunterOrStr
from ..models.enums.cohort_get_edge_hunter import CohortGetEdgeHunterOrStr
from ..models.enums.direction import DirectionOrStr
from ..models.enums.expand0_xinsider_com_markets_api import Expand0XinsiderComMarketsApiOrStr
from ..models.enums.expand_get_market_snapshot import ExpandGetMarketSnapshotOrStr
from ..models.enums.kind_sports import KindSportsOrStr
from ..models.enums.min_grade_c import MinGradeC, MinGradeCOrStr
from ..models.enums.min_grade_variant_ejgovv import MinGradeVariantEjgovv, MinGradeVariantEjgovvOrStr
from ..models.enums.outcome_get_market_holders import OutcomeGetMarketHolders, OutcomeGetMarketHoldersOrStr
from ..models.enums.platform0_xinsider_com_markets_api import (
    Platform0XinsiderComMarketsApi,
    Platform0XinsiderComMarketsApiOrStr,
)
from ..models.enums.platform_all import PlatformAll, PlatformAllOrStr
from ..models.enums.resolution_get_market_candles import ResolutionGetMarketCandles, ResolutionGetMarketCandlesOrStr
from ..models.enums.sort0_xinsider_com_markets_api import Sort0XinsiderComMarketsApi, Sort0XinsiderComMarketsApiOrStr
from ..models.enums.status_active_all import StatusActiveAll, StatusActiveAllOrStr
from ..models.enums.timeframe import Timeframe, TimeframeOrStr
from ..models.enums.view import View, ViewOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..models.unions.api_v1_edge_hunter_response import ApiV1EdgeHunterResponse
from ..server.server import Server


class Markets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MarketsWithRawResponse(client, server, auth)

    def batch_get_market_flow(
        self,
        body: ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsFlowBatchResponse:
        """Returns each market's flow and top positions for 1-25 raw provider condition_id values. Results preserve
        request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before
        execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search or explore.

        Args:
            body: Batch market-flow request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ordered batch market-flow results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. The request
                body is over 1048576 bytes. error.code is bad_request, error.reason is payload_too_large and error.param
                is body. The body was not sent as Content-Type: application/json. error.code is bad_request,
                error.reason is unsupported_media_type and error.param is content-type. Account is locked Rate limit
                exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
                window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint
                /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD
                and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go
                usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on
                Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs N item
                units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 =
                200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a caller
                may spend their plan's entire request minute on full 25-item batches without the item budget being what
                stops them. The REQUEST budget is the effective ceiling, and batching is never the more expensive
                choice. The item budget can still deny at a sliding-window boundary (both counters carry the previous
                window forward with a floor, and the item counter runs 25x the request counter), so honor a 429 from
                either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and
                RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_market_flow(
                body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def batch_get_market_intel(
        self,
        body: ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsIntelBatchResponse:
        """Deprecated since #16312: use POST /api/v1/markets/flow/batch, which returns the same items under object
        market_flow_batch. This path stays live until its sunset on 2027-02-01 (#29351), keeps object
        market_intel_batch, and answers with Deprecation, Sunset and successor Link headers; from that date it answers
        410 Gone with error.code endpoint_retired. Returns each market's flow and top positions for 1-25 raw provider
        condition_id values. Results preserve request order, duplicate inputs return duplicate rows, and each item is
        charged one batch item unit before execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search
        or explore.

        Args:
            body: Batch market-intelligence request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ordered batch market intelligence results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. The request
                body is over 1048576 bytes. error.code is bad_request, error.reason is payload_too_large and error.param
                is body. The body was not sent as Content-Type: application/json. error.code is bad_request,
                error.reason is unsupported_media_type and error.param is content-type. Account is locked Rate limit
                exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
                window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint
                /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD
                and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go
                usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on
                Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs N item
                units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 =
                200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a caller
                may spend their plan's entire request minute on full 25-item batches without the item budget being what
                stops them. The REQUEST budget is the effective ceiling, and batching is never the more expensive
                choice. The item budget can still deny at a sliding-window boundary (both counters carry the previous
                window forward with a floor, and the item counter runs 25x the request counter), so honor a 429 from
                either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and
                RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.batch_get_market_intel(
                body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def explore_markets(
        self,
        *,
        category: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        platform: Platform0XinsiderComMarketsApiOrStr | None = Platform0XinsiderComMarketsApi.POLYMARKET,
        sort: Sort0XinsiderComMarketsApiOrStr | None = Sort0XinsiderComMarketsApi.TRENDING,
        cursor: str | None = None,
        limit: int | None = 24,
        q: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsExploreResponse:
        """Browse whale-active titled markets with category, platform, status, and keyword filters. Explore is
        Polymarket-only: the platform parameter is accepted for backward-compatibility but every request returns
        Polymarket markets. Paginates visible discovery entries rather than raw market rows, returns live
        category/platform facets alongside grouped event clusters or standalone markets, and includes total on the first
        page only. Each grouped event contains at most 12 markets, retaining the selected representative within that
        cap. Categories come straight from provider metadata (Polymarket Gamma) and facets are flat value/label/count
        rows. Returns sports and esports markets only (#27411).

        Args:
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Facet values are returned as the canonical bucket. Sports and esports only (#27411): a category
                outside them returns 400 bad_request with param category and names the accepted buckets.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            platform: Filter by source platform. Explore is Polymarket-only; polymarket is the only supported value and
                the parameter is accepted for backward-compatibility but does not change the result set.
            sort: Sort order for the discovery feed. ``large_trades`` ranks by large-trade activity; ``whales`` is its
                deprecated spelling and selects the same order until its sunset on 2027-02-01 (#29352); from then it
                answers 400 bad_request.
            cursor: Opaque pagination cursor from the previous response.
            limit: Page size. Out-of-range values are clamped to 1..48.
            q: Keyword search against market titles. At most 64 characters before whitespace trimming.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Grouped market discovery results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is
                locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on
                Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote
                MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and
                the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.explore_markets(
                category=category,
                status=status,
                platform=platform,
                sort=sort,
                cursor=cursor,
                limit=limit,
                q=q,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_edge_hunter(
        self,
        *,
        view: ViewOrStr | None = View.BOARD,
        category: str | None = None,
        cohort: CohortGetEdgeHunterOrStr | None = None,
        admission: AdmissionGetEdgeHunterOrStr | None = None,
        min_grade: MinGradeVariantEjgovvOrStr | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        horizon_hours: int | None = None,
        kind: KindSportsOrStr | None = None,
        sports: list[str] | None = None,
        leagues: list[str] | None = None,
        market_types: list[str] | None = None,
        condition_ids: list[str] | None = None,
        event_slugs: list[str] | None = None,
        series_slugs: list[str] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1EdgeHunterResponse:
        """Max-only canonical Edge Hunter API with board, signals and observations views. An active Pro credential
        receives 403 forbidden with reason max_plan_required. Default board admission and ordering remain compatible: B
        grade floor, 30-row cap, 48-hour kickoff horizon, full Max projection and both current outcome quotes. Board
        outcomes include nullable token_id; the full signal includes nullable backed token_id, ranked_at copied from the
        frozen signal_created_at, and the existing aggregate category_skill evidence. Quote ts/validated_at and
        metadata_updated_at retain their separate meanings; none is wallet entry cost. Board quotes read verified
        display-price and websocket caches only, with no inline provider request or request-triggered REST refresh.
        Uncached outcomes remain null; retained quotes keep their original observation clock and existing retention
        bound. Board category, min_grade and limit are configurable; horizon clamps 1..48 and cap clamps 1..30. total
        counts selected admitted rows before the cap. Signals exposes full ranked records and category-skill/source
        evidence with default B grade floor, 12-hour horizon (clamp 1..48), page limit 20 (clamp 1..100) and cursor.
        Observations requires wider_holder, in_play or emerging_pile and retains full records, verified token IDs,
        midpoint price marks, holder/provider/directional clocks, snapshot_as_of, degraded, degradation_reasons,
        coverage and source-generation/category funnel evidence. Required degradation_reasons records each operational
        cause with canonical sport or null for generation-wide evidence, and is empty only for a healthy generation. For
        sports and esports reads, the first four coverage counts stay global across cohort/category/selectors;
        selected_observations counts matching rows before pagination and returned_observations equals data.length. An
        unmappable legacy category retains its zero-work empty generation with all coverage counts zero and no
        degradation reasons, without reading the all-sports cache. Intentional capacity_limited input, the one-page
        holder bound (holder_scan_complete=false, counted in coverage.incomplete_holder_markets) and
        board_upcoming_status=not_configured do not by themselves degrade a generation. Reconciled terminals prove
        accounting, not complete holder coverage. Observation horizon stays 48 hours with 12-hour in-play kickoff
        lookback and 30-second live snapshot ceiling. In-play additionally requires a coherent nonfuture original
        live-source clock no older than 30 seconds at publication and every served reuse; compute and missed-pass grace
        never renew that clock. Provider-confirmed live membership is observed independently of rendered scores, quotes
        and holder enrichment. UI refresh-marker expiry or score invalidation alone does not invalidate a separately
        observed provider membership. Explicit provider-source invalidation or an invalid, incomplete, future, expired
        or missing source remains unavailable. When one scheduled observation refresh misses its deadline, other cohorts
        may keep serving the last snapshot for up to 45 more seconds, with its age in meta.cache_age_s and its
        completion time in snapshot_as_of; a second missed refresh in a row returns 503 read_model_warming. An expired
        in-play source returns 503 read_model_warming even within generation grace. Funnel diagnostics describe the
        warmed generation/category accounting rather than the selected league/type/ID input census.
        admission=most_held_48h with cohort=wider_holder opts in to the most-held selection instead of the default one:
        per sport, up to 8 markets kicking off within 48 hours, most graded holders first, then volume, then soonest
        kickoff, at most 4 per event, recomputed every refresh; every row carries admitted_by most_held_48h, the
        response echoes admission, and funnel, coverage and degradation describe that selection.

        Args:
            view: Response mode. board preserves the full quoted board; signals exposes ranked records and category
                evidence; observations exposes cohort measurements and accountable funnel evidence. Defaults to board.
            category: Legacy canonical bucket alias, now accepted in every view. Provider aliases canonicalize: NFL
                reaches Football and EPL reaches Soccer. Use leagues for a league-specific selection. An unmappable
                non-sport category returns an empty result and echoes category non_sport. Combines with other selection
                axes using AND.
            cohort: Required for view=observations; wider_holder, in_play or emerging_pile. Rejected for board and
                signals. wider_holder covers pregame markets that view=signals does not list at its widest selection
                (horizon_hours=48, min_grade=B, no selector), so until kickoff a market is read in one view or the
                other. A market view=signals lists leaves wider_holder as primary_slate_candidate, and is a wider_holder
                candidate again in the first refresh after view=signals stops listing it; signals_as_of names the
                view=signals snapshot each refresh read. Each refresh evaluates at most 8 markets per sport and cohort,
                wider_holder by soonest kickoff (most graded holders first among equal kickoffs) and in_play by most
                graded holders, so a market among a sport's 8 soonest stays evaluated until its game starts.
                wider_holder also evaluates up to 8 more markets per sport that kick off within 24 hours, most graded
                holders first, so the most-held markets appear up to a day before kickoff. Each of these keeps its place
                in later refreshes until its game starts while its holder page still shows a card or could not be read,
                so a more-held market waits for a free place instead of displacing it. Each row's admitted_by names its
                place, most_held or soonest_kickoff. The rest count in coverage.capacity_limited_markets. Emerging pile
                is a wider-holder projection with sharp_pct in [0.75,0.85), complete holder scans and future kickoff,
                not an independent population or arrival history.
            admission: Opt-in admission rule for view=observations with cohort=wider_holder; rejected for every other
                view and cohort. most_held_48h returns the most-held selection instead of the default one: per sport, up
                to 8 wider_holder markets kicking off within 48 hours, most graded holders first, then most volume, then
                soonest kickoff, at most 4 per event. It is recomputed every refresh and keeps no place, so a more-held
                market displaces a less-held one; markets view=signals lists stay excluded. Every row carries
                admitted_by most_held_48h, including a market the default selection also evaluates, and the response
                echoes admission. funnel, coverage, degraded and degradation_reasons describe this selection: a
                wider_holder candidate it did not take counts as capacity_limited. Its markets that no default place
                covers are read after every default market, at most once per 10 minutes, so a row can rest on a holder
                page up to 15 minutes old (holder_snapshot_at). Omit for the default selection. Cursors and ETags bind
                it.
            min_grade: Board and signals: S, A or B, default B. Requires a piled-side holder at the selected grade floor
                or better, without removing other holders. Rejected for observations.
            limit: Board row cap defaults to 30 and clamps integer values to 1..30; total counts selected admitted rows
                before the cap. Signals and observations page size defaults to 20 and clamps to 1..100.
            cursor: Opaque canonical Edge Hunter cursor from next_cursor. Bound to view, every normalized selection
                axis, grade/horizon where applicable, source snapshot and ordering; observations also bind cohort,
                admission and emerging cutoff. Changed selections or replaced snapshots return cursor_expired. Rejected
                in board.
            horizon_hours: Kickoff window for board (default 48) or signals (default 12). Integer values clamp to 1..48.
                Rejected for observations, whose pre-game universe is fixed at 48 hours with a 12-hour in-play kickoff
                lookback.
            kind: All views: sports excludes the Esports bucket; esports selects only Esports. Omit for both. Combines
                with other selections using AND. Selected reads echo normalized selection and require frozen metadata
                readiness.
            sports: Canonical sport buckets, including Esports and Table Tennis, matched case-insensitively. Unknown
                names and league aliases such as NFL are rejected in sports; use category for legacy bucket aliases or
                leagues for exact league selection. Omission covers every sport admitted by the selected view. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            leagues: Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or
                valorant. Known wire/tag aliases normalize; other provider keys match exact lowercase identity. This is
                separate from category: category=NFL selects Football, while leagues=nfl selects NFL only. Read
                market_context.league for authoritative values. All views. Repeat this query key or put comma-separated
                values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before
                deduplication. Values within this axis match OR; different selected axes match AND. An empty selection
                is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and
                ETags.
            market_types: Exact provider sports_market_type values. This is an open provider taxonomy, distinct from
                exact market IDs. Read market_context.market_type; missing selected metadata excludes the row. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            condition_ids: Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases
                normalize to raw IDs. Unknown well-formed IDs return an empty result. All views. Repeat this query key
                or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100
                supplied values before deduplication. Values within this axis match OR; different selected axes match
                AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound
                to advanced cursors and ETags.
            event_slugs: Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix
                guessing. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            series_slugs: Exact provider series slugs. Read market_context.series_slug; a missing selected series
                excludes the row. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            x_query_validation: Set to strict to reject unsupported query names. By default, unknown query names are
                ignored and reported in X-Query-Ignored.
            if_none_match: Conditional validator for view=signals or view=observations only. A semantic match returns
                304 with no body. The default board does not emit ETag or return 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One of the full board, ranked signals collection or cohort observations collection, selected by view. ETag
            is emitted only for advanced views; Cache-Control is private, no-cache for both advanced views.

        Raises:
            ApiError: Invalid view, selector value or view-specific query value; empty or over-100 selector list;
                bracket selector name; missing observation cohort; parameter belonging to another view;
                invalid/mismatched cursor or cursor_expired after a snapshot refresh. Send integers for horizon_hours
                and limit and S/A/B for board or signals min_grade. With X-Query-Validation: strict, an unsupported
                query name returns unknown_query_parameter. Missing or invalid API key Active Pro or Max subscription
                required for paid data. Edge Hunter additionally requires Max; an active Pro credential receives 403
                max_plan_required. Forbidden. error.reason max_plan_required: the key is valid and its account is on
                Pro, but this route is part of Max; every Pro route keeps working with the same key, and error.message
                names the upgrade URL (https://0xinsider.com/pricing). Without a reason, the account was deleted. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error A fresh warmed generation or required frozen selection sidecar is
                unavailable for any view. No request holder/provider computation occurs. Retry-After: 5 identifies the
                bounded retry time; missing metadata never widens a selected result. For view=observations with
                cohort=wider_holder or emerging_pile it also means no request named this sport (or, without a category,
                one of the sports) in the last 30 minutes, so the generation did not read its pregame holders: the
                request restarts those reads, Retry-After is 45 and the retry normally serves. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_edge_hunter(
                view=view,
                category=category,
                cohort=cohort,
                admission=admission,
                min_grade=min_grade,
                limit=limit,
                cursor=cursor,
                horizon_hours=horizon_hours,
                kind=kind,
                sports=sports,
                leagues=leagues,
                market_types=market_types,
                condition_ids=condition_ids,
                event_slugs=event_slugs,
                series_slugs=series_slugs,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_market_candles(
        self,
        condition_id: str,
        *,
        resolution: ResolutionGetMarketCandlesOrStr | None = ResolutionGetMarketCandles._1D,
        from_: int | None = None,
        to: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketCandlesResponse:
        """Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the
        Polymarket CLOB prices-history series (the same series the market-detail chart renders; covers open and resolved
        markets). Because the stored data is daily, a 1d bucket typically carries one point so its open/high/low/close
        all equal that day's close; 1w aggregates real OHLC across the observed daily closes. No intraday fidelity is
        fabricated. Query field names and recognized values are URL-decoded; duplicate recognized fields use the last
        value and unknown fields are ignored. When both bounds are present, from must be less than or equal to to;
        malformed or inverted bounds answer 400.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            resolution: Bucketing granularity. 1d aggregates by UTC calendar day, 1w by ISO week (Monday 00:00 UTC
                start). Defaults to 1d.
            from_: Exclusive lower bound as a URL-decoded unix timestamp in seconds; points at or before this timestamp
                are omitted (the underlying daily snapshot read filters bucket_start > from). If to is also present,
                from must be less than or equal to to. Note: for resolution=1w a surviving mid-week point can yield a
                weekly candle whose t (Monday 00:00 UTC) precedes from.
            to: Inclusive upper bound as a URL-decoded unix timestamp in seconds; points after this timestamp are
                omitted. If from is also present, from must be less than or equal to to.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Provider-first market candles

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_market_candles(
                condition_id,
                resolution=resolution,
                from_=from_,
                to=to,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_market_context_markdown(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Authenticated, self-contained Polymarket market evidence document. Renders the same typed data as the market
        snapshot with trust included: identity, outcome labels and tokens, cached quotes, liquidity, live sports, and
        per-source freshness or unavailable reasons. Provider text is encoded as indented JSON data. Accepts raw or
        mkt_-prefixed condition IDs. Unknown markets return 404. No ETag or conditional requests; use the snapshot JSON
        route for those.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market evidence document (Markdown)

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_market_context_markdown(
                condition_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_market_flow(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketFlowResponse:
        """Canonical since #16312; GET /api/v1/market/{condition_id}/intel is its deprecated alias and serves the same
        body under object market_intel. One market's flow and top positions: the signed flow of every tracked large
        trade in the window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell
        volumes, and the top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One market's flow and top positions

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_market_flow(
                condition_id,
                timeframe=timeframe,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_market_holders(
        self,
        condition_id: str,
        *,
        outcome: OutcomeGetMarketHoldersOrStr | None = OutcomeGetMarketHolders.ALL,
        min_grade: MinGradeVariantEjgovvOrStr | None = MinGradeVariantEjgovv.B,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketHoldersResponse:
        """The graded holder roster of one market, the list a Pick of the Day shows for its market, for any Polymarket
        market: every S/A/B wallet with open shares on either outcome, from a complete provider holder scan, each with
        its shares, Polymarket's own currentValue for the leg, its grade, its win record in the market's category, and
        its badges. Both outcomes are listed; a wallet holding both is listed once on its net side. Ordered by
        current_value_usd DESC, then shares DESC, then address. The roster is computed at most once a minute per market
        and shared by every caller; a page is cut from that roster, so paging is cheap and ``total`` is exact. An answer
        whose scan saw no wallet at all (``scan.wallet_count`` 0), on an open market before its end date, is kept for up
        to an hour while no trade in that market is seen after the scan; ``meta.cache_age_s`` gives its age. The route
        never widens past the graded cohort: ``scan.wallet_count`` reports every wallet the walk saw, graded or not. An
        incomplete, unstable or failed scan is a 503 with Retry-After, never a shorter list. Cold reads are shared per
        account (#28752): a request for a market with no cached roster and no cached complete scan walks Polymarket, and
        an account may start 6 such walks a minute, in bursts of up to 400. Over that share the answer is 429
        rate_limited with error.reason cold_read_limited and Retry-After, and nothing is walked; a market whose roster
        or scan is cached, including one another caller just read, still answers and spends no share. A complete scan in
        which no S, A or B wallet holds either outcome is a 200 with an empty holders list and zero totals; retrying
        cannot change it. The cohort is S, A and B by the wallet's current grade (``traders.latest_grade``); a C, D, F
        or ungraded wallet is never listed here and appears only inside ``scan.wallet_count``. A count here will not
        match GET /api/v1/positions for the same market, and the cohort is only one of three reasons: /positions reads
        the ``wallet_positions`` mirror rather than this live provider scan, and without a ``wallet`` its ``min_size``
        defaults to 100 USD, so it drops the smaller legs this route keeps. Read a difference as all three, never as a
        grade count. This is current state and takes no as-of parameter: the roster is at most 60 s old over a provider
        walk at most 180 s old (an answer with no wallet at all, at most an hour), and ``scan.fetched_at`` is the only
        timestamp on it. For a point-in-time roster, snapshot this route yourself on your own schedule; the one frozen
        roster the API serves is ``display_holders`` on GET /api/v1/pick-of-the-day, for that pick's market and backed
        side at publication.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            outcome: Keep holders netting one side. ``all`` (default) lists both.
            min_grade: Narrow within the graded cohort: ``S`` keeps S, ``A`` keeps S and A, ``B`` (default) keeps S, A
                and B. ``C``, ``D`` and ``F`` are rejected with 400: the route lists the S/A/B cohort only. The cohort
                is the wallet's current grade (``traders.latest_grade``), so no value here reaches a C, D, F or ungraded
                holder; those are counted only in ``scan.wallet_count``. ``min_grade=D`` on GET /api/v1/positions does
                return C and D, which is one of the three reasons the two routes' counts differ for the same market.
            limit: Maximum holders per page. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from the previous response's next_cursor. New cursors carry an absolute
                next offset bound to normalized condition_id, outcome and effective min_grade, so limit can change
                without skipping or repeating rows on the same roster. Different market/filter bindings return 400
                bad_request with param=cursor; omitted filters match all/B and mkt_-prefixed IDs match their raw
                condition_id. Page-only cursors from before 2026-10-02 are no longer accepted and return 400 bad_request
                with param=cursor; restart without a cursor. A cursor remains valid across roster refreshes, which can
                still repeat or skip holders as the live roster changes.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of the market's graded holder roster.

        Raises:
            ApiError: Invalid request parameter, malformed cursor, or cursor belonging to a different market, outcome or
                effective min_grade (error.param=cursor). Missing or invalid API key Active Pro subscription required.
                The key is valid but the account has no active Pro subscription; error.reason is subscription_inactive
                and error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error The holder scan could not be served: the
                provider walk was incomplete, unstable, unavailable, or ran past its 20 s budget, or the roster's
                single-flight lease expired with nothing published. The body's error.reason is read_model_warming; retry
                after Retry-After. A shorter list is never served in place of the market. ``error`` is ``ApiErrorModel |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_market_holders(
                condition_id,
                outcome=outcome,
                min_grade=min_grade,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_market_intel(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketIntelResponse:
        """Deprecated since #16312: use GET /api/v1/market/{condition_id}/flow, which serves the same body under object
        market_flow. This path stays live until its sunset on 2027-02-01 (#29351), keeps object market_intel, and
        answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code
        endpoint_retired. One market's flow and top positions: the signed flow of every tracked large trade in the
        window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell volumes, and the
        top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market intelligence

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_market_intel(
                condition_id,
                timeframe=timeframe,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_market_snapshot(
        self,
        condition_id: str,
        *,
        expand: list[Expand0XinsiderComMarketsApiOrStr] | None = None,
        expand_query: list[ExpandGetMarketSnapshotOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketSnapshotResponse:
        """Provider-first market card snapshot with canonical identity, outcome labels, cached top-of-book when
        available, liquidity, live sports context, and explicit freshness/unavailable states.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            expand: Backward-compatible alias for expand. Repeatable: trust.
            expand_query: Include trust metadata for current_price and spread_bps. Repeatable: trust.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Provider-first market snapshot

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_market_snapshot(
                condition_id,
                expand=expand,
                expand_query=expand_query,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_pre_game_side_observations(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Service unavailable. On this route a 503 has TWO distinct causes;
                branch on error.reason. (1) error.reason="read_model_warming": the requested endpoint cannot serve its
                read model yet. Exact causes are endpoint-specific and can include a cold or contended refresh or a
                dependency that prevented refresh; consult that endpoint's contract and do not infer dependency health
                from this shared reason. This is endpoint-local unavailability, not rate limiting: retry only this route
                after Retry-After (or error.retry_at), and do not feed it into a rate-limit backoff shared with other
                endpoints. (2) no error.reason: the Redis-backed authenticated rate limiter is unavailable and the
                middleware failed closed; Retry-After is the seconds until it probes Redis again. Both carry
                error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be split per cause) and
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. This endpoint is
                retired. error.code and error.reason are endpoint_retired; error.doc_url names Edge Hunter. Stop calling
                this path and migrate to GET /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(self._with_raw_response.list_pre_game_side_observations(request_options=request_options))

    def list_pre_game_sides(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown This endpoint is retired. error.code and error.reason are
                endpoint_retired; error.doc_url names Edge Hunter. Stop calling this path and migrate to GET
                /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(self._with_raw_response.list_pre_game_sides(request_options=request_options))

    def list_sharp_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsSharpMoneyFlowsResponse:
        """Canonical path for ranked sharp-money flows; /api/v1/markets/smart-money-flows remains live as a deprecated
        byte-identical alias of it. Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow
        over a requested timeframe. Use this discovery endpoint to answer where sharp money is flowing before drilling
        into a specific market with /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor
        carrying the first-page as_of timestamp, normalized effective filters, ranking revision and aggregate collection
        revision; a changed filter or collection returns ``cursor_expired`` so callers request the first page again.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked market sharp-money flows

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Account access denied The handler did not answer inside the
                server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_sharp_money_flows(
                timeframe=timeframe,
                limit=limit,
                cursor=cursor,
                category=category,
                platform=platform,
                min_grade=min_grade,
                direction=direction,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_smart_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsSmartMoneyFlowsResponse:
        """Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow over a requested timeframe.
        Use this discovery endpoint to answer where sharp money is flowing before drilling into a specific market with
        /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor carrying the first-page as_of
        timestamp, normalized effective filters, ranking revision and aggregate collection revision; a changed filter or
        collection returns ``cursor_expired`` so callers request the first page again. Deprecated alias of GET
        /api/v1/markets/sharp-money-flows, kept live until its sunset on 2027-02-01 (#29351); every response carries
        ``Deprecation: @1783276950`` (RFC 9745, 2026-07-05T18:42:30Z) and a ``Link`` to the successor
        (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027
        00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked market sharp-money flows

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Account access denied The handler did not answer inside the
                server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_smart_money_flows(
                timeframe=timeframe,
                limit=limit,
                cursor=cursor,
                category=category,
                platform=platform,
                min_grade=min_grade,
                direction=direction,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_sports_edge_observations(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Service unavailable. On this route a 503 has TWO distinct causes;
                branch on error.reason. (1) error.reason="read_model_warming": the requested endpoint cannot serve its
                read model yet. Exact causes are endpoint-specific and can include a cold or contended refresh or a
                dependency that prevented refresh; consult that endpoint's contract and do not infer dependency health
                from this shared reason. This is endpoint-local unavailability, not rate limiting: retry only this route
                after Retry-After (or error.retry_at), and do not feed it into a rate-limit backoff shared with other
                endpoints. (2) no error.reason: the Redis-backed authenticated rate limiter is unavailable and the
                middleware failed closed; Retry-After is the seconds until it probes Redis again. Both carry
                error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be split per cause) and
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. This endpoint is
                retired. error.code and error.reason are endpoint_retired; error.doc_url names Edge Hunter. Stop calling
                this path and migrate to GET /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(self._with_raw_response.list_sports_edge_observations(request_options=request_options))

    def list_sports_edge_signals(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown This endpoint is retired. error.code and error.reason are
                endpoint_retired; error.doc_url names Edge Hunter. Stop calling this path and migrate to GET
                /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(self._with_raw_response.list_sports_edge_signals(request_options=request_options))

    def search_markets(
        self,
        q: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsSearchResponse:
        """Search prediction markets by keyword. Returns representative market matches with status, category, and
        platform metadata. Cursor pagination advances over grouped market results rather than raw sub-market rows.
        Returns sports and esports markets only (#27411).

        Args:
            q: Search query. Must be 1-512 characters before whitespace trimming and non-empty after trimming.
            limit: Maximum number of matching markets to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            category: Filter by category. Sports and esports only (#27411): a category outside them returns 400
                bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Search results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is
                locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on
                Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote
                MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and
                the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.search_markets(
                q,
                limit=limit,
                cursor=cursor,
                status=status,
                category=category,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MarketsWithRawResponse:
        return self._with_raw_response


class AsyncMarkets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMarketsWithRawResponse(client, server, auth)

    async def batch_get_market_flow(
        self,
        body: ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsFlowBatchResponse:
        """Returns each market's flow and top positions for 1-25 raw provider condition_id values. Results preserve
        request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before
        execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search or explore.

        Args:
            body: Batch market-flow request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ordered batch market-flow results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. The request
                body is over 1048576 bytes. error.code is bad_request, error.reason is payload_too_large and error.param
                is body. The body was not sent as Content-Type: application/json. error.code is bad_request,
                error.reason is unsupported_media_type and error.param is content-type. Account is locked Rate limit
                exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
                window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint
                /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD
                and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go
                usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on
                Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs N item
                units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 =
                200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a caller
                may spend their plan's entire request minute on full 25-item batches without the item budget being what
                stops them. The REQUEST budget is the effective ceiling, and batching is never the more expensive
                choice. The item budget can still deny at a sliding-window boundary (both counters carry the previous
                window forward with a floor, and the item counter runs 25x the request counter), so honor a 429 from
                either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and
                RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_market_flow(
                body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def batch_get_market_intel(
        self,
        body: ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsIntelBatchResponse:
        """Deprecated since #16312: use POST /api/v1/markets/flow/batch, which returns the same items under object
        market_flow_batch. This path stays live until its sunset on 2027-02-01 (#29351), keeps object
        market_intel_batch, and answers with Deprecation, Sunset and successor Link headers; from that date it answers
        410 Gone with error.code endpoint_retired. Returns each market's flow and top positions for 1-25 raw provider
        condition_id values. Results preserve request order, duplicate inputs return duplicate rows, and each item is
        charged one batch item unit before execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search
        or explore.

        Args:
            body: Batch market-intelligence request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ordered batch market intelligence results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. The request
                body is over 1048576 bytes. error.code is bad_request, error.reason is payload_too_large and error.param
                is body. The body was not sent as Content-Type: application/json. error.code is bad_request,
                error.reason is unsupported_media_type and error.param is content-type. Account is locked Rate limit
                exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
                window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint
                /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD
                and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go
                usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on
                Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs N item
                units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 =
                200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a caller
                may spend their plan's entire request minute on full 25-item batches without the item budget being what
                stops them. The REQUEST budget is the effective ceiling, and batching is never the more expensive
                choice. The item budget can still deny at a sliding-window boundary (both counters carry the previous
                window forward with a floor, and the item counter runs 25x the request counter), so honor a 429 from
                either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and
                RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_market_intel(
                body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def explore_markets(
        self,
        *,
        category: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        platform: Platform0XinsiderComMarketsApiOrStr | None = Platform0XinsiderComMarketsApi.POLYMARKET,
        sort: Sort0XinsiderComMarketsApiOrStr | None = Sort0XinsiderComMarketsApi.TRENDING,
        cursor: str | None = None,
        limit: int | None = 24,
        q: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsExploreResponse:
        """Browse whale-active titled markets with category, platform, status, and keyword filters. Explore is
        Polymarket-only: the platform parameter is accepted for backward-compatibility but every request returns
        Polymarket markets. Paginates visible discovery entries rather than raw market rows, returns live
        category/platform facets alongside grouped event clusters or standalone markets, and includes total on the first
        page only. Each grouped event contains at most 12 markets, retaining the selected representative within that
        cap. Categories come straight from provider metadata (Polymarket Gamma) and facets are flat value/label/count
        rows. Returns sports and esports markets only (#27411).

        Args:
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Facet values are returned as the canonical bucket. Sports and esports only (#27411): a category
                outside them returns 400 bad_request with param category and names the accepted buckets.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            platform: Filter by source platform. Explore is Polymarket-only; polymarket is the only supported value and
                the parameter is accepted for backward-compatibility but does not change the result set.
            sort: Sort order for the discovery feed. ``large_trades`` ranks by large-trade activity; ``whales`` is its
                deprecated spelling and selects the same order until its sunset on 2027-02-01 (#29352); from then it
                answers 400 bad_request.
            cursor: Opaque pagination cursor from the previous response.
            limit: Page size. Out-of-range values are clamped to 1..48.
            q: Keyword search against market titles. At most 64 characters before whitespace trimming.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Grouped market discovery results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is
                locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on
                Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote
                MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and
                the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.explore_markets(
                category=category,
                status=status,
                platform=platform,
                sort=sort,
                cursor=cursor,
                limit=limit,
                q=q,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_edge_hunter(
        self,
        *,
        view: ViewOrStr | None = View.BOARD,
        category: str | None = None,
        cohort: CohortGetEdgeHunterOrStr | None = None,
        admission: AdmissionGetEdgeHunterOrStr | None = None,
        min_grade: MinGradeVariantEjgovvOrStr | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        horizon_hours: int | None = None,
        kind: KindSportsOrStr | None = None,
        sports: list[str] | None = None,
        leagues: list[str] | None = None,
        market_types: list[str] | None = None,
        condition_ids: list[str] | None = None,
        event_slugs: list[str] | None = None,
        series_slugs: list[str] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1EdgeHunterResponse:
        """Max-only canonical Edge Hunter API with board, signals and observations views. An active Pro credential
        receives 403 forbidden with reason max_plan_required. Default board admission and ordering remain compatible: B
        grade floor, 30-row cap, 48-hour kickoff horizon, full Max projection and both current outcome quotes. Board
        outcomes include nullable token_id; the full signal includes nullable backed token_id, ranked_at copied from the
        frozen signal_created_at, and the existing aggregate category_skill evidence. Quote ts/validated_at and
        metadata_updated_at retain their separate meanings; none is wallet entry cost. Board quotes read verified
        display-price and websocket caches only, with no inline provider request or request-triggered REST refresh.
        Uncached outcomes remain null; retained quotes keep their original observation clock and existing retention
        bound. Board category, min_grade and limit are configurable; horizon clamps 1..48 and cap clamps 1..30. total
        counts selected admitted rows before the cap. Signals exposes full ranked records and category-skill/source
        evidence with default B grade floor, 12-hour horizon (clamp 1..48), page limit 20 (clamp 1..100) and cursor.
        Observations requires wider_holder, in_play or emerging_pile and retains full records, verified token IDs,
        midpoint price marks, holder/provider/directional clocks, snapshot_as_of, degraded, degradation_reasons,
        coverage and source-generation/category funnel evidence. Required degradation_reasons records each operational
        cause with canonical sport or null for generation-wide evidence, and is empty only for a healthy generation. For
        sports and esports reads, the first four coverage counts stay global across cohort/category/selectors;
        selected_observations counts matching rows before pagination and returned_observations equals data.length. An
        unmappable legacy category retains its zero-work empty generation with all coverage counts zero and no
        degradation reasons, without reading the all-sports cache. Intentional capacity_limited input, the one-page
        holder bound (holder_scan_complete=false, counted in coverage.incomplete_holder_markets) and
        board_upcoming_status=not_configured do not by themselves degrade a generation. Reconciled terminals prove
        accounting, not complete holder coverage. Observation horizon stays 48 hours with 12-hour in-play kickoff
        lookback and 30-second live snapshot ceiling. In-play additionally requires a coherent nonfuture original
        live-source clock no older than 30 seconds at publication and every served reuse; compute and missed-pass grace
        never renew that clock. Provider-confirmed live membership is observed independently of rendered scores, quotes
        and holder enrichment. UI refresh-marker expiry or score invalidation alone does not invalidate a separately
        observed provider membership. Explicit provider-source invalidation or an invalid, incomplete, future, expired
        or missing source remains unavailable. When one scheduled observation refresh misses its deadline, other cohorts
        may keep serving the last snapshot for up to 45 more seconds, with its age in meta.cache_age_s and its
        completion time in snapshot_as_of; a second missed refresh in a row returns 503 read_model_warming. An expired
        in-play source returns 503 read_model_warming even within generation grace. Funnel diagnostics describe the
        warmed generation/category accounting rather than the selected league/type/ID input census.
        admission=most_held_48h with cohort=wider_holder opts in to the most-held selection instead of the default one:
        per sport, up to 8 markets kicking off within 48 hours, most graded holders first, then volume, then soonest
        kickoff, at most 4 per event, recomputed every refresh; every row carries admitted_by most_held_48h, the
        response echoes admission, and funnel, coverage and degradation describe that selection.

        Args:
            view: Response mode. board preserves the full quoted board; signals exposes ranked records and category
                evidence; observations exposes cohort measurements and accountable funnel evidence. Defaults to board.
            category: Legacy canonical bucket alias, now accepted in every view. Provider aliases canonicalize: NFL
                reaches Football and EPL reaches Soccer. Use leagues for a league-specific selection. An unmappable
                non-sport category returns an empty result and echoes category non_sport. Combines with other selection
                axes using AND.
            cohort: Required for view=observations; wider_holder, in_play or emerging_pile. Rejected for board and
                signals. wider_holder covers pregame markets that view=signals does not list at its widest selection
                (horizon_hours=48, min_grade=B, no selector), so until kickoff a market is read in one view or the
                other. A market view=signals lists leaves wider_holder as primary_slate_candidate, and is a wider_holder
                candidate again in the first refresh after view=signals stops listing it; signals_as_of names the
                view=signals snapshot each refresh read. Each refresh evaluates at most 8 markets per sport and cohort,
                wider_holder by soonest kickoff (most graded holders first among equal kickoffs) and in_play by most
                graded holders, so a market among a sport's 8 soonest stays evaluated until its game starts.
                wider_holder also evaluates up to 8 more markets per sport that kick off within 24 hours, most graded
                holders first, so the most-held markets appear up to a day before kickoff. Each of these keeps its place
                in later refreshes until its game starts while its holder page still shows a card or could not be read,
                so a more-held market waits for a free place instead of displacing it. Each row's admitted_by names its
                place, most_held or soonest_kickoff. The rest count in coverage.capacity_limited_markets. Emerging pile
                is a wider-holder projection with sharp_pct in [0.75,0.85), complete holder scans and future kickoff,
                not an independent population or arrival history.
            admission: Opt-in admission rule for view=observations with cohort=wider_holder; rejected for every other
                view and cohort. most_held_48h returns the most-held selection instead of the default one: per sport, up
                to 8 wider_holder markets kicking off within 48 hours, most graded holders first, then most volume, then
                soonest kickoff, at most 4 per event. It is recomputed every refresh and keeps no place, so a more-held
                market displaces a less-held one; markets view=signals lists stay excluded. Every row carries
                admitted_by most_held_48h, including a market the default selection also evaluates, and the response
                echoes admission. funnel, coverage, degraded and degradation_reasons describe this selection: a
                wider_holder candidate it did not take counts as capacity_limited. Its markets that no default place
                covers are read after every default market, at most once per 10 minutes, so a row can rest on a holder
                page up to 15 minutes old (holder_snapshot_at). Omit for the default selection. Cursors and ETags bind
                it.
            min_grade: Board and signals: S, A or B, default B. Requires a piled-side holder at the selected grade floor
                or better, without removing other holders. Rejected for observations.
            limit: Board row cap defaults to 30 and clamps integer values to 1..30; total counts selected admitted rows
                before the cap. Signals and observations page size defaults to 20 and clamps to 1..100.
            cursor: Opaque canonical Edge Hunter cursor from next_cursor. Bound to view, every normalized selection
                axis, grade/horizon where applicable, source snapshot and ordering; observations also bind cohort,
                admission and emerging cutoff. Changed selections or replaced snapshots return cursor_expired. Rejected
                in board.
            horizon_hours: Kickoff window for board (default 48) or signals (default 12). Integer values clamp to 1..48.
                Rejected for observations, whose pre-game universe is fixed at 48 hours with a 12-hour in-play kickoff
                lookback.
            kind: All views: sports excludes the Esports bucket; esports selects only Esports. Omit for both. Combines
                with other selections using AND. Selected reads echo normalized selection and require frozen metadata
                readiness.
            sports: Canonical sport buckets, including Esports and Table Tennis, matched case-insensitively. Unknown
                names and league aliases such as NFL are rejected in sports; use category for legacy bucket aliases or
                leagues for exact league selection. Omission covers every sport admitted by the selected view. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            leagues: Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or
                valorant. Known wire/tag aliases normalize; other provider keys match exact lowercase identity. This is
                separate from category: category=NFL selects Football, while leagues=nfl selects NFL only. Read
                market_context.league for authoritative values. All views. Repeat this query key or put comma-separated
                values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before
                deduplication. Values within this axis match OR; different selected axes match AND. An empty selection
                is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and
                ETags.
            market_types: Exact provider sports_market_type values. This is an open provider taxonomy, distinct from
                exact market IDs. Read market_context.market_type; missing selected metadata excludes the row. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            condition_ids: Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases
                normalize to raw IDs. Unknown well-formed IDs return an empty result. All views. Repeat this query key
                or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100
                supplied values before deduplication. Values within this axis match OR; different selected axes match
                AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound
                to advanced cursors and ETags.
            event_slugs: Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix
                guessing. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            series_slugs: Exact provider series slugs. Read market_context.series_slug; a missing selected series
                excludes the row. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            x_query_validation: Set to strict to reject unsupported query names. By default, unknown query names are
                ignored and reported in X-Query-Ignored.
            if_none_match: Conditional validator for view=signals or view=observations only. A semantic match returns
                304 with no body. The default board does not emit ETag or return 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One of the full board, ranked signals collection or cohort observations collection, selected by view. ETag
            is emitted only for advanced views; Cache-Control is private, no-cache for both advanced views.

        Raises:
            ApiError: Invalid view, selector value or view-specific query value; empty or over-100 selector list;
                bracket selector name; missing observation cohort; parameter belonging to another view;
                invalid/mismatched cursor or cursor_expired after a snapshot refresh. Send integers for horizon_hours
                and limit and S/A/B for board or signals min_grade. With X-Query-Validation: strict, an unsupported
                query name returns unknown_query_parameter. Missing or invalid API key Active Pro or Max subscription
                required for paid data. Edge Hunter additionally requires Max; an active Pro credential receives 403
                max_plan_required. Forbidden. error.reason max_plan_required: the key is valid and its account is on
                Pro, but this route is part of Max; every Pro route keeps working with the same key, and error.message
                names the upgrade URL (https://0xinsider.com/pricing). Without a reason, the account was deleted. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error A fresh warmed generation or required frozen selection sidecar is
                unavailable for any view. No request holder/provider computation occurs. Retry-After: 5 identifies the
                bounded retry time; missing metadata never widens a selected result. For view=observations with
                cohort=wider_holder or emerging_pile it also means no request named this sport (or, without a category,
                one of the sports) in the last 30 minutes, so the generation did not read its pregame holders: the
                request restarts those reads, Retry-After is 45 and the retry normally serves. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_edge_hunter(
                view=view,
                category=category,
                cohort=cohort,
                admission=admission,
                min_grade=min_grade,
                limit=limit,
                cursor=cursor,
                horizon_hours=horizon_hours,
                kind=kind,
                sports=sports,
                leagues=leagues,
                market_types=market_types,
                condition_ids=condition_ids,
                event_slugs=event_slugs,
                series_slugs=series_slugs,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_market_candles(
        self,
        condition_id: str,
        *,
        resolution: ResolutionGetMarketCandlesOrStr | None = ResolutionGetMarketCandles._1D,
        from_: int | None = None,
        to: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketCandlesResponse:
        """Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the
        Polymarket CLOB prices-history series (the same series the market-detail chart renders; covers open and resolved
        markets). Because the stored data is daily, a 1d bucket typically carries one point so its open/high/low/close
        all equal that day's close; 1w aggregates real OHLC across the observed daily closes. No intraday fidelity is
        fabricated. Query field names and recognized values are URL-decoded; duplicate recognized fields use the last
        value and unknown fields are ignored. When both bounds are present, from must be less than or equal to to;
        malformed or inverted bounds answer 400.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            resolution: Bucketing granularity. 1d aggregates by UTC calendar day, 1w by ISO week (Monday 00:00 UTC
                start). Defaults to 1d.
            from_: Exclusive lower bound as a URL-decoded unix timestamp in seconds; points at or before this timestamp
                are omitted (the underlying daily snapshot read filters bucket_start > from). If to is also present,
                from must be less than or equal to to. Note: for resolution=1w a surviving mid-week point can yield a
                weekly candle whose t (Monday 00:00 UTC) precedes from.
            to: Inclusive upper bound as a URL-decoded unix timestamp in seconds; points after this timestamp are
                omitted. If from is also present, from must be less than or equal to to.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Provider-first market candles

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_market_candles(
                condition_id,
                resolution=resolution,
                from_=from_,
                to=to,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_market_context_markdown(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Authenticated, self-contained Polymarket market evidence document. Renders the same typed data as the market
        snapshot with trust included: identity, outcome labels and tokens, cached quotes, liquidity, live sports, and
        per-source freshness or unavailable reasons. Provider text is encoded as indented JSON data. Accepts raw or
        mkt_-prefixed condition IDs. Unknown markets return 404. No ETag or conditional requests; use the snapshot JSON
        route for those.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market evidence document (Markdown)

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_market_context_markdown(
                condition_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_market_flow(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketFlowResponse:
        """Canonical since #16312; GET /api/v1/market/{condition_id}/intel is its deprecated alias and serves the same
        body under object market_intel. One market's flow and top positions: the signed flow of every tracked large
        trade in the window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell
        volumes, and the top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One market's flow and top positions

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_market_flow(
                condition_id,
                timeframe=timeframe,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_market_holders(
        self,
        condition_id: str,
        *,
        outcome: OutcomeGetMarketHoldersOrStr | None = OutcomeGetMarketHolders.ALL,
        min_grade: MinGradeVariantEjgovvOrStr | None = MinGradeVariantEjgovv.B,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketHoldersResponse:
        """The graded holder roster of one market, the list a Pick of the Day shows for its market, for any Polymarket
        market: every S/A/B wallet with open shares on either outcome, from a complete provider holder scan, each with
        its shares, Polymarket's own currentValue for the leg, its grade, its win record in the market's category, and
        its badges. Both outcomes are listed; a wallet holding both is listed once on its net side. Ordered by
        current_value_usd DESC, then shares DESC, then address. The roster is computed at most once a minute per market
        and shared by every caller; a page is cut from that roster, so paging is cheap and ``total`` is exact. An answer
        whose scan saw no wallet at all (``scan.wallet_count`` 0), on an open market before its end date, is kept for up
        to an hour while no trade in that market is seen after the scan; ``meta.cache_age_s`` gives its age. The route
        never widens past the graded cohort: ``scan.wallet_count`` reports every wallet the walk saw, graded or not. An
        incomplete, unstable or failed scan is a 503 with Retry-After, never a shorter list. Cold reads are shared per
        account (#28752): a request for a market with no cached roster and no cached complete scan walks Polymarket, and
        an account may start 6 such walks a minute, in bursts of up to 400. Over that share the answer is 429
        rate_limited with error.reason cold_read_limited and Retry-After, and nothing is walked; a market whose roster
        or scan is cached, including one another caller just read, still answers and spends no share. A complete scan in
        which no S, A or B wallet holds either outcome is a 200 with an empty holders list and zero totals; retrying
        cannot change it. The cohort is S, A and B by the wallet's current grade (``traders.latest_grade``); a C, D, F
        or ungraded wallet is never listed here and appears only inside ``scan.wallet_count``. A count here will not
        match GET /api/v1/positions for the same market, and the cohort is only one of three reasons: /positions reads
        the ``wallet_positions`` mirror rather than this live provider scan, and without a ``wallet`` its ``min_size``
        defaults to 100 USD, so it drops the smaller legs this route keeps. Read a difference as all three, never as a
        grade count. This is current state and takes no as-of parameter: the roster is at most 60 s old over a provider
        walk at most 180 s old (an answer with no wallet at all, at most an hour), and ``scan.fetched_at`` is the only
        timestamp on it. For a point-in-time roster, snapshot this route yourself on your own schedule; the one frozen
        roster the API serves is ``display_holders`` on GET /api/v1/pick-of-the-day, for that pick's market and backed
        side at publication.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            outcome: Keep holders netting one side. ``all`` (default) lists both.
            min_grade: Narrow within the graded cohort: ``S`` keeps S, ``A`` keeps S and A, ``B`` (default) keeps S, A
                and B. ``C``, ``D`` and ``F`` are rejected with 400: the route lists the S/A/B cohort only. The cohort
                is the wallet's current grade (``traders.latest_grade``), so no value here reaches a C, D, F or ungraded
                holder; those are counted only in ``scan.wallet_count``. ``min_grade=D`` on GET /api/v1/positions does
                return C and D, which is one of the three reasons the two routes' counts differ for the same market.
            limit: Maximum holders per page. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from the previous response's next_cursor. New cursors carry an absolute
                next offset bound to normalized condition_id, outcome and effective min_grade, so limit can change
                without skipping or repeating rows on the same roster. Different market/filter bindings return 400
                bad_request with param=cursor; omitted filters match all/B and mkt_-prefixed IDs match their raw
                condition_id. Page-only cursors from before 2026-10-02 are no longer accepted and return 400 bad_request
                with param=cursor; restart without a cursor. A cursor remains valid across roster refreshes, which can
                still repeat or skip holders as the live roster changes.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One page of the market's graded holder roster.

        Raises:
            ApiError: Invalid request parameter, malformed cursor, or cursor belonging to a different market, outcome or
                effective min_grade (error.param=cursor). Missing or invalid API key Active Pro subscription required.
                The key is valid but the account has no active Pro subscription; error.reason is subscription_inactive
                and error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error The holder scan could not be served: the
                provider walk was incomplete, unstable, unavailable, or ran past its 20 s budget, or the roster's
                single-flight lease expired with nothing published. The body's error.reason is read_model_warming; retry
                after Retry-After. A shorter list is never served in place of the market. ``error`` is ``ApiErrorModel |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_market_holders(
                condition_id,
                outcome=outcome,
                min_grade=min_grade,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_market_intel(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketIntelResponse:
        """Deprecated since #16312: use GET /api/v1/market/{condition_id}/flow, which serves the same body under object
        market_flow. This path stays live until its sunset on 2027-02-01 (#29351), keeps object market_intel, and
        answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code
        endpoint_retired. One market's flow and top positions: the signed flow of every tracked large trade in the
        window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell volumes, and the
        top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market intelligence

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_market_intel(
                condition_id,
                timeframe=timeframe,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_market_snapshot(
        self,
        condition_id: str,
        *,
        expand: list[Expand0XinsiderComMarketsApiOrStr] | None = None,
        expand_query: list[ExpandGetMarketSnapshotOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketSnapshotResponse:
        """Provider-first market card snapshot with canonical identity, outcome labels, cached top-of-book when
        available, liquidity, live sports context, and explicit freshness/unavailable states.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            expand: Backward-compatible alias for expand. Repeatable: trust.
            expand_query: Include trust metadata for current_price and spread_bps. Repeatable: trust.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Provider-first market snapshot

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27303): the market is real but outside product scope -- 0xinsider
                serves sports and esports markets only. This is terminal: stop requesting this market. Without
                error.reason, no stored market has this condition_id. Both carry error.code="not_found". The handler did
                not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
                response carries Retry-After and error.retry_at; on a mutation it carries neither, because the request
                may have completed on the server: check its state before repeating it, and reuse its Idempotency-Key.
                Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
                Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On
                the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list,
                notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no
                monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500
                batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A batch with
                N requested items costs N item units, including duplicate and invalid items. 2500 = 100 requests x 25
                items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy through the
                request limiter at all: a caller may spend their plan's entire request minute on full 25-item batches
                without the item budget being what stops them. The REQUEST budget is the effective ceiling, and batching
                is never the more expensive choice. The item budget can still deny at a sliding-window boundary (both
                counters carry the previous window forward with a floor, and the item counter runs 25x the request
                counter), so honor a 429 from either. Over-quota batches return 429 with Retry-After plus
                RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done. (3) The monthly
                quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC calendar month.
                Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20 per 1,000 on a
                monthly invoice, up to four times the included allowance (2,000,000 requests for Pro); without it, from
                October 1, 2026, the next request answers 429 rate_limited with error.reason monthly_quota_exceeded and
                a Retry-After to the month's reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A
                refused request is not counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and
                X-Monthly-Quota-Reset (unix seconds, the first of next month) are on every response a route answers for
                a counted request, on the monthly-quota 429, and on GET /api/v1/me and GET /api/v1/usage, which read the
                month without spending it. Any other refusal or failure before the route runs, such as a per-minute 429
                or a 401, carries none, nor does a remote MCP message other than tools/call. (4) The per-address budget:
                1200 requests/minute per IP, shared by every caller behind one address and counted before
                authentication, on every route. A 429 from it carries error.reason ip_rate_limited and describes that
                bucket in RateLimit-*; a throttled address (sustained over-limit traffic) carries error.reason
                ip_throttled with a Retry-After of minutes to days, and a request before it does not shorten the
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id.
                Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after the per-process
                outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_market_snapshot(
                condition_id,
                expand=expand,
                expand_query=expand_query,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_pre_game_side_observations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Service unavailable. On this route a 503 has TWO distinct causes;
                branch on error.reason. (1) error.reason="read_model_warming": the requested endpoint cannot serve its
                read model yet. Exact causes are endpoint-specific and can include a cold or contended refresh or a
                dependency that prevented refresh; consult that endpoint's contract and do not infer dependency health
                from this shared reason. This is endpoint-local unavailability, not rate limiting: retry only this route
                after Retry-After (or error.retry_at), and do not feed it into a rate-limit backoff shared with other
                endpoints. (2) no error.reason: the Redis-backed authenticated rate limiter is unavailable and the
                middleware failed closed; Retry-After is the seconds until it probes Redis again. Both carry
                error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be split per cause) and
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. This endpoint is
                retired. error.code and error.reason are endpoint_retired; error.doc_url names Edge Hunter. Stop calling
                this path and migrate to GET /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.list_pre_game_side_observations(request_options=request_options))

    async def list_pre_game_sides(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown This endpoint is retired. error.code and error.reason are
                endpoint_retired; error.doc_url names Edge Hunter. Stop calling this path and migrate to GET
                /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.list_pre_game_sides(request_options=request_options))

    async def list_sharp_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsSharpMoneyFlowsResponse:
        """Canonical path for ranked sharp-money flows; /api/v1/markets/smart-money-flows remains live as a deprecated
        byte-identical alias of it. Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow
        over a requested timeframe. Use this discovery endpoint to answer where sharp money is flowing before drilling
        into a specific market with /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor
        carrying the first-page as_of timestamp, normalized effective filters, ranking revision and aggregate collection
        revision; a changed filter or collection returns ``cursor_expired`` so callers request the first page again.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked market sharp-money flows

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Account access denied The handler did not answer inside the
                server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_sharp_money_flows(
                timeframe=timeframe,
                limit=limit,
                cursor=cursor,
                category=category,
                platform=platform,
                min_grade=min_grade,
                direction=direction,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_smart_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsSmartMoneyFlowsResponse:
        """Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow over a requested timeframe.
        Use this discovery endpoint to answer where sharp money is flowing before drilling into a specific market with
        /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor carrying the first-page as_of
        timestamp, normalized effective filters, ranking revision and aggregate collection revision; a changed filter or
        collection returns ``cursor_expired`` so callers request the first page again. Deprecated alias of GET
        /api/v1/markets/sharp-money-flows, kept live until its sunset on 2027-02-01 (#29351); every response carries
        ``Deprecation: @1783276950`` (RFC 9745, 2026-07-05T18:42:30Z) and a ``Link`` to the successor
        (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027
        00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked market sharp-money flows

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Account access denied The handler did not answer inside the
                server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_smart_money_flows(
                timeframe=timeframe,
                limit=limit,
                cursor=cursor,
                category=category,
                platform=platform,
                min_grade=min_grade,
                direction=direction,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_sports_edge_observations(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Service unavailable. On this route a 503 has TWO distinct causes;
                branch on error.reason. (1) error.reason="read_model_warming": the requested endpoint cannot serve its
                read model yet. Exact causes are endpoint-specific and can include a cold or contended refresh or a
                dependency that prevented refresh; consult that endpoint's contract and do not infer dependency health
                from this shared reason. This is endpoint-local unavailability, not rate limiting: retry only this route
                after Retry-After (or error.retry_at), and do not feed it into a rate-limit backoff shared with other
                endpoints. (2) no error.reason: the Redis-backed authenticated rate limiter is unavailable and the
                middleware failed closed; Retry-After is the seconds until it probes Redis again. Both carry
                error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be split per cause) and
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. This endpoint is
                retired. error.code and error.reason are endpoint_retired; error.doc_url names Edge Hunter. Stop calling
                this path and migrate to GET /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.list_sports_edge_observations(request_options=request_options))

    async def list_sports_edge_signals(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Bad request. On this cursor-paginated route a 400 has TWO distinct causes; branch on error.reason.
                (1) error.reason="cursor_expired" (with error.param="cursor"): the pagination cursor was invalidated by
                an upstream data change mid-walk (e.g. the ranking snapshot behind the page refreshed). It is NOT a
                malformed parameter and NOT a reason to stop: recovery is mechanical -- re-request the first page and
                walk forward again. There is deliberately no Retry-After and no error.retry_at, because waiting changes
                nothing. (2) no error.reason: an ordinary invalid request parameter -- check error.param when present,
                otherwise error.message. Both carry error.code="bad_request" (a FROZEN contract value), so error.reason
                is the discriminator. Missing or invalid API key Active Pro subscription required. The key is valid but
                the account has no active Pro subscription; error.reason is subscription_inactive and error.message
                names the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Forbidden: the credential cannot access this account. The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
                sliding-window boundary (both counters carry the previous window forward with a floor, and the item
                counter runs 25x the request counter), so honor a 429 from either. Over-quota batches return 429 with
                Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset before any item work is done.
                (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000 authenticated requests per UTC
                calendar month. Over the plan's included requests: with pay as you go on, the excess bills at USD 0.20
                per 1,000 on a monthly invoice, up to four times the included allowance (2,000,000 requests for Pro);
                without it, from October 1, 2026, the next request answers 429 rate_limited with error.reason
                monthly_quota_exceeded and a Retry-After to the month's reset. Pay-as-you-go accounts receive the same
                refusal at their ceiling. A refused request is not counted. X-Monthly-Quota-Limit,
                X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of next month) are on
                every response a route answers for a counted request, on the monthly-quota 429, and on GET /api/v1/me
                and GET /api/v1/usage, which read the month without spending it. Any other refusal or failure before the
                route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP message other than
                tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every caller behind one
                address and counted before authentication, on every route. A 429 from it carries error.reason
                ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained over-limit
                traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a request before
                it does not shorten the cooldown. Every 429 is the standard error envelope with meta.request_id equal to
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown This endpoint is retired. error.code and error.reason are
                endpoint_retired; error.doc_url names Edge Hunter. Stop calling this path and migrate to GET
                /api/v1/edge-hunter. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.list_sports_edge_signals(request_options=request_options))

    async def search_markets(
        self,
        q: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1MarketsSearchResponse:
        """Search prediction markets by keyword. Returns representative market matches with status, category, and
        platform metadata. Cursor pagination advances over grouped market results rather than raw sub-market rows.
        Returns sports and esports markets only (#27411).

        Args:
            q: Search query. Must be 1-512 characters before whitespace trimming and non-empty after trimming.
            limit: Maximum number of matching markets to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            category: Filter by category. Sports and esports only (#27411): a category outside them returns 400
                bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Search results

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is
                locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on
                Max (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote
                MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and
                the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
                pay-as-you-go usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute
                per user on Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs
                N item units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro,
                5000 = 200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a
                caller may spend their plan's entire request minute on full 25-item batches without the item budget
                being what stops them. The REQUEST budget is the effective ceiling, and batching is never the more
                expensive choice. The item budget can still deny at a sliding-window boundary (both counters carry the
                previous window forward with a floor, and the item counter runs 25x the request counter), so honor a 429
                from either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining,
                and RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
                includes 2,000,000 authenticated requests per UTC calendar month. Over the plan's included requests:
                with pay as you go on, the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the
                included allowance (2,000,000 requests for Pro); without it, from October 1, 2026, the next request
                answers 429 rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's
                reset. Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not
                counted. X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the
                first of next month) are on every response a route answers for a counted request, on the monthly-quota
                429, and on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other
                refusal or failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a
                remote MCP message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP,
                shared by every caller behind one address and counted before authentication, on every route. A 429 from
                it carries error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address
                (sustained over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days,
                and a request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.search_markets(
                q,
                limit=limit,
                cursor=cursor,
                status=status,
                category=category,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMarketsWithRawResponse:
        return self._with_raw_response


class MarketsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_market_flow(
        self,
        body: ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsFlowBatchResponse, BatchGetMarketFlowErrorBody]:
        """Returns each market's flow and top positions for 1-25 raw provider condition_id values. Results preserve
        request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before
        execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search or explore.

        Args:
            body: Batch market-flow request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/markets/flow/batch"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketsFlowBatchResponse],
            error_mapper=batch_get_market_flow_error_mapper,
            request_options=request_options,
        )

    def batch_get_market_intel(
        self,
        body: ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsIntelBatchResponse, BatchGetMarketIntelErrorBody]:
        """Deprecated since #16312: use POST /api/v1/markets/flow/batch, which returns the same items under object
        market_flow_batch. This path stays live until its sunset on 2027-02-01 (#29351), keeps object
        market_intel_batch, and answers with Deprecation, Sunset and successor Link headers; from that date it answers
        410 Gone with error.code endpoint_retired. Returns each market's flow and top positions for 1-25 raw provider
        condition_id values. Results preserve request order, duplicate inputs return duplicate rows, and each item is
        charged one batch item unit before execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search
        or explore.

        Args:
            body: Batch market-intelligence request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/markets/intel/batch"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketsIntelBatchResponse],
            error_mapper=batch_get_market_intel_error_mapper,
            request_options=request_options,
        )

    def explore_markets(
        self,
        *,
        category: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        platform: Platform0XinsiderComMarketsApiOrStr | None = Platform0XinsiderComMarketsApi.POLYMARKET,
        sort: Sort0XinsiderComMarketsApiOrStr | None = Sort0XinsiderComMarketsApi.TRENDING,
        cursor: str | None = None,
        limit: int | None = 24,
        q: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsExploreResponse, ExploreMarketsErrorBody]:
        """Browse whale-active titled markets with category, platform, status, and keyword filters. Explore is
        Polymarket-only: the platform parameter is accepted for backward-compatibility but every request returns
        Polymarket markets. Paginates visible discovery entries rather than raw market rows, returns live
        category/platform facets alongside grouped event clusters or standalone markets, and includes total on the first
        page only. Each grouped event contains at most 12 markets, retaining the selected representative within that
        cap. Categories come straight from provider metadata (Polymarket Gamma) and facets are flat value/label/count
        rows. Returns sports and esports markets only (#27411).

        Args:
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Facet values are returned as the canonical bucket. Sports and esports only (#27411): a category
                outside them returns 400 bad_request with param category and names the accepted buckets.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            platform: Filter by source platform. Explore is Polymarket-only; polymarket is the only supported value and
                the parameter is accepted for backward-compatibility but does not change the result set.
            sort: Sort order for the discovery feed. ``large_trades`` ranks by large-trade activity; ``whales`` is its
                deprecated spelling and selects the same order until its sunset on 2027-02-01 (#29352); from then it
                answers 400 bad_request.
            cursor: Opaque pagination cursor from the previous response.
            limit: Page size. Out-of-range values are clamped to 1..48.
            q: Keyword search against market titles. At most 64 characters before whitespace trimming.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/explore"),
            query_params=[
                param[str | None]("category", category),
                param[StatusActiveAllOrStr | None]("status", status),
                param[Platform0XinsiderComMarketsApiOrStr | None]("platform", platform),
                param[Sort0XinsiderComMarketsApiOrStr | None]("sort", sort),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("q", q),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketsExploreResponse],
            error_mapper=explore_markets_error_mapper,
            request_options=request_options,
        )

    def get_edge_hunter(
        self,
        *,
        view: ViewOrStr | None = View.BOARD,
        category: str | None = None,
        cohort: CohortGetEdgeHunterOrStr | None = None,
        admission: AdmissionGetEdgeHunterOrStr | None = None,
        min_grade: MinGradeVariantEjgovvOrStr | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        horizon_hours: int | None = None,
        kind: KindSportsOrStr | None = None,
        sports: list[str] | None = None,
        leagues: list[str] | None = None,
        market_types: list[str] | None = None,
        condition_ids: list[str] | None = None,
        event_slugs: list[str] | None = None,
        series_slugs: list[str] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1EdgeHunterResponse, GetEdgeHunterErrorBody]:
        """Max-only canonical Edge Hunter API with board, signals and observations views. An active Pro credential
        receives 403 forbidden with reason max_plan_required. Default board admission and ordering remain compatible: B
        grade floor, 30-row cap, 48-hour kickoff horizon, full Max projection and both current outcome quotes. Board
        outcomes include nullable token_id; the full signal includes nullable backed token_id, ranked_at copied from the
        frozen signal_created_at, and the existing aggregate category_skill evidence. Quote ts/validated_at and
        metadata_updated_at retain their separate meanings; none is wallet entry cost. Board quotes read verified
        display-price and websocket caches only, with no inline provider request or request-triggered REST refresh.
        Uncached outcomes remain null; retained quotes keep their original observation clock and existing retention
        bound. Board category, min_grade and limit are configurable; horizon clamps 1..48 and cap clamps 1..30. total
        counts selected admitted rows before the cap. Signals exposes full ranked records and category-skill/source
        evidence with default B grade floor, 12-hour horizon (clamp 1..48), page limit 20 (clamp 1..100) and cursor.
        Observations requires wider_holder, in_play or emerging_pile and retains full records, verified token IDs,
        midpoint price marks, holder/provider/directional clocks, snapshot_as_of, degraded, degradation_reasons,
        coverage and source-generation/category funnel evidence. Required degradation_reasons records each operational
        cause with canonical sport or null for generation-wide evidence, and is empty only for a healthy generation. For
        sports and esports reads, the first four coverage counts stay global across cohort/category/selectors;
        selected_observations counts matching rows before pagination and returned_observations equals data.length. An
        unmappable legacy category retains its zero-work empty generation with all coverage counts zero and no
        degradation reasons, without reading the all-sports cache. Intentional capacity_limited input, the one-page
        holder bound (holder_scan_complete=false, counted in coverage.incomplete_holder_markets) and
        board_upcoming_status=not_configured do not by themselves degrade a generation. Reconciled terminals prove
        accounting, not complete holder coverage. Observation horizon stays 48 hours with 12-hour in-play kickoff
        lookback and 30-second live snapshot ceiling. In-play additionally requires a coherent nonfuture original
        live-source clock no older than 30 seconds at publication and every served reuse; compute and missed-pass grace
        never renew that clock. Provider-confirmed live membership is observed independently of rendered scores, quotes
        and holder enrichment. UI refresh-marker expiry or score invalidation alone does not invalidate a separately
        observed provider membership. Explicit provider-source invalidation or an invalid, incomplete, future, expired
        or missing source remains unavailable. When one scheduled observation refresh misses its deadline, other cohorts
        may keep serving the last snapshot for up to 45 more seconds, with its age in meta.cache_age_s and its
        completion time in snapshot_as_of; a second missed refresh in a row returns 503 read_model_warming. An expired
        in-play source returns 503 read_model_warming even within generation grace. Funnel diagnostics describe the
        warmed generation/category accounting rather than the selected league/type/ID input census.
        admission=most_held_48h with cohort=wider_holder opts in to the most-held selection instead of the default one:
        per sport, up to 8 markets kicking off within 48 hours, most graded holders first, then volume, then soonest
        kickoff, at most 4 per event, recomputed every refresh; every row carries admitted_by most_held_48h, the
        response echoes admission, and funnel, coverage and degradation describe that selection.

        Args:
            view: Response mode. board preserves the full quoted board; signals exposes ranked records and category
                evidence; observations exposes cohort measurements and accountable funnel evidence. Defaults to board.
            category: Legacy canonical bucket alias, now accepted in every view. Provider aliases canonicalize: NFL
                reaches Football and EPL reaches Soccer. Use leagues for a league-specific selection. An unmappable
                non-sport category returns an empty result and echoes category non_sport. Combines with other selection
                axes using AND.
            cohort: Required for view=observations; wider_holder, in_play or emerging_pile. Rejected for board and
                signals. wider_holder covers pregame markets that view=signals does not list at its widest selection
                (horizon_hours=48, min_grade=B, no selector), so until kickoff a market is read in one view or the
                other. A market view=signals lists leaves wider_holder as primary_slate_candidate, and is a wider_holder
                candidate again in the first refresh after view=signals stops listing it; signals_as_of names the
                view=signals snapshot each refresh read. Each refresh evaluates at most 8 markets per sport and cohort,
                wider_holder by soonest kickoff (most graded holders first among equal kickoffs) and in_play by most
                graded holders, so a market among a sport's 8 soonest stays evaluated until its game starts.
                wider_holder also evaluates up to 8 more markets per sport that kick off within 24 hours, most graded
                holders first, so the most-held markets appear up to a day before kickoff. Each of these keeps its place
                in later refreshes until its game starts while its holder page still shows a card or could not be read,
                so a more-held market waits for a free place instead of displacing it. Each row's admitted_by names its
                place, most_held or soonest_kickoff. The rest count in coverage.capacity_limited_markets. Emerging pile
                is a wider-holder projection with sharp_pct in [0.75,0.85), complete holder scans and future kickoff,
                not an independent population or arrival history.
            admission: Opt-in admission rule for view=observations with cohort=wider_holder; rejected for every other
                view and cohort. most_held_48h returns the most-held selection instead of the default one: per sport, up
                to 8 wider_holder markets kicking off within 48 hours, most graded holders first, then most volume, then
                soonest kickoff, at most 4 per event. It is recomputed every refresh and keeps no place, so a more-held
                market displaces a less-held one; markets view=signals lists stay excluded. Every row carries
                admitted_by most_held_48h, including a market the default selection also evaluates, and the response
                echoes admission. funnel, coverage, degraded and degradation_reasons describe this selection: a
                wider_holder candidate it did not take counts as capacity_limited. Its markets that no default place
                covers are read after every default market, at most once per 10 minutes, so a row can rest on a holder
                page up to 15 minutes old (holder_snapshot_at). Omit for the default selection. Cursors and ETags bind
                it.
            min_grade: Board and signals: S, A or B, default B. Requires a piled-side holder at the selected grade floor
                or better, without removing other holders. Rejected for observations.
            limit: Board row cap defaults to 30 and clamps integer values to 1..30; total counts selected admitted rows
                before the cap. Signals and observations page size defaults to 20 and clamps to 1..100.
            cursor: Opaque canonical Edge Hunter cursor from next_cursor. Bound to view, every normalized selection
                axis, grade/horizon where applicable, source snapshot and ordering; observations also bind cohort,
                admission and emerging cutoff. Changed selections or replaced snapshots return cursor_expired. Rejected
                in board.
            horizon_hours: Kickoff window for board (default 48) or signals (default 12). Integer values clamp to 1..48.
                Rejected for observations, whose pre-game universe is fixed at 48 hours with a 12-hour in-play kickoff
                lookback.
            kind: All views: sports excludes the Esports bucket; esports selects only Esports. Omit for both. Combines
                with other selections using AND. Selected reads echo normalized selection and require frozen metadata
                readiness.
            sports: Canonical sport buckets, including Esports and Table Tennis, matched case-insensitively. Unknown
                names and league aliases such as NFL are rejected in sports; use category for legacy bucket aliases or
                leagues for exact league selection. Omission covers every sport admitted by the selected view. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            leagues: Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or
                valorant. Known wire/tag aliases normalize; other provider keys match exact lowercase identity. This is
                separate from category: category=NFL selects Football, while leagues=nfl selects NFL only. Read
                market_context.league for authoritative values. All views. Repeat this query key or put comma-separated
                values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before
                deduplication. Values within this axis match OR; different selected axes match AND. An empty selection
                is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and
                ETags.
            market_types: Exact provider sports_market_type values. This is an open provider taxonomy, distinct from
                exact market IDs. Read market_context.market_type; missing selected metadata excludes the row. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            condition_ids: Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases
                normalize to raw IDs. Unknown well-formed IDs return an empty result. All views. Repeat this query key
                or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100
                supplied values before deduplication. Values within this axis match OR; different selected axes match
                AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound
                to advanced cursors and ETags.
            event_slugs: Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix
                guessing. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            series_slugs: Exact provider series slugs. Read market_context.series_slug; a missing selected series
                excludes the row. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            x_query_validation: Set to strict to reject unsupported query names. By default, unknown query names are
                ignored and reported in X-Query-Ignored.
            if_none_match: Conditional validator for view=signals or view=observations only. A semantic match returns
                304 with no body. The default board does not emit ETag or return 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/edge-hunter"),
            query_params=[
                param[ViewOrStr | None]("view", view),
                param[str | None]("category", category),
                param[CohortGetEdgeHunterOrStr | None]("cohort", cohort),
                param[AdmissionGetEdgeHunterOrStr | None]("admission", admission),
                param[MinGradeVariantEjgovvOrStr | None]("min_grade", min_grade),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[int | None]("horizon_hours", horizon_hours),
                param[KindSportsOrStr | None]("kind", kind),
                param[list[str] | None]("sports", sports),
                param[list[str] | None]("leagues", leagues),
                param[list[str] | None]("market_types", market_types),
                param[list[str] | None]("condition_ids", condition_ids),
                param[list[str] | None]("event_slugs", event_slugs),
                param[list[str] | None]("series_slugs", series_slugs),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1EdgeHunterResponse],
            error_mapper=get_edge_hunter_error_mapper,
            request_options=request_options,
        )

    def get_market_candles(
        self,
        condition_id: str,
        *,
        resolution: ResolutionGetMarketCandlesOrStr | None = ResolutionGetMarketCandles._1D,
        from_: int | None = None,
        to: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketCandlesResponse, GetMarketCandlesErrorBody]:
        """Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the
        Polymarket CLOB prices-history series (the same series the market-detail chart renders; covers open and resolved
        markets). Because the stored data is daily, a 1d bucket typically carries one point so its open/high/low/close
        all equal that day's close; 1w aggregates real OHLC across the observed daily closes. No intraday fidelity is
        fabricated. Query field names and recognized values are URL-decoded; duplicate recognized fields use the last
        value and unknown fields are ignored. When both bounds are present, from must be less than or equal to to;
        malformed or inverted bounds answer 400.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            resolution: Bucketing granularity. 1d aggregates by UTC calendar day, 1w by ISO week (Monday 00:00 UTC
                start). Defaults to 1d.
            from_: Exclusive lower bound as a URL-decoded unix timestamp in seconds; points at or before this timestamp
                are omitted (the underlying daily snapshot read filters bucket_start > from). If to is also present,
                from must be less than or equal to to. Note: for resolution=1w a surviving mid-week point can yield a
                weekly candle whose t (Monday 00:00 UTC) precedes from.
            to: Inclusive upper bound as a URL-decoded unix timestamp in seconds; points after this timestamp are
                omitted. If from is also present, from must be less than or equal to to.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/candles"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[
                param[ResolutionGetMarketCandlesOrStr | None]("resolution", resolution),
                param[int | None]("from", from_),
                param[int | None]("to", to),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketCandlesResponse],
            error_mapper=get_market_candles_error_mapper,
            request_options=request_options,
        )

    def get_market_context_markdown(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, GetMarketContextMarkdownErrorBody]:
        """Authenticated, self-contained Polymarket market evidence document. Renders the same typed data as the market
        snapshot with trust included: identity, outcome labels and tokens, cached quotes, liquidity, live sports, and
        per-source freshness or unavailable reasons. Provider text is encoded as indented JSON data. Accepts raw or
        mkt_-prefixed condition IDs. Unknown markets return 404. No ETag or conditional requests; use the snapshot JSON
        route for those.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/context.md"),
            path_params=[param[str]("condition_id", condition_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=text_decoder[str],
            error_mapper=get_market_context_markdown_error_mapper,
            request_options=request_options,
        )

    def get_market_flow(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketFlowResponse, GetMarketFlowErrorBody]:
        """Canonical since #16312; GET /api/v1/market/{condition_id}/intel is its deprecated alias and serves the same
        body under object market_intel. One market's flow and top positions: the signed flow of every tracked large
        trade in the window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell
        volumes, and the top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/flow"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[param[TimeframeOrStr | None]("timeframe", timeframe)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketFlowResponse],
            error_mapper=get_market_flow_error_mapper,
            request_options=request_options,
        )

    def get_market_holders(
        self,
        condition_id: str,
        *,
        outcome: OutcomeGetMarketHoldersOrStr | None = OutcomeGetMarketHolders.ALL,
        min_grade: MinGradeVariantEjgovvOrStr | None = MinGradeVariantEjgovv.B,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketHoldersResponse, GetMarketHoldersErrorBody]:
        """The graded holder roster of one market, the list a Pick of the Day shows for its market, for any Polymarket
        market: every S/A/B wallet with open shares on either outcome, from a complete provider holder scan, each with
        its shares, Polymarket's own currentValue for the leg, its grade, its win record in the market's category, and
        its badges. Both outcomes are listed; a wallet holding both is listed once on its net side. Ordered by
        current_value_usd DESC, then shares DESC, then address. The roster is computed at most once a minute per market
        and shared by every caller; a page is cut from that roster, so paging is cheap and ``total`` is exact. An answer
        whose scan saw no wallet at all (``scan.wallet_count`` 0), on an open market before its end date, is kept for up
        to an hour while no trade in that market is seen after the scan; ``meta.cache_age_s`` gives its age. The route
        never widens past the graded cohort: ``scan.wallet_count`` reports every wallet the walk saw, graded or not. An
        incomplete, unstable or failed scan is a 503 with Retry-After, never a shorter list. Cold reads are shared per
        account (#28752): a request for a market with no cached roster and no cached complete scan walks Polymarket, and
        an account may start 6 such walks a minute, in bursts of up to 400. Over that share the answer is 429
        rate_limited with error.reason cold_read_limited and Retry-After, and nothing is walked; a market whose roster
        or scan is cached, including one another caller just read, still answers and spends no share. A complete scan in
        which no S, A or B wallet holds either outcome is a 200 with an empty holders list and zero totals; retrying
        cannot change it. The cohort is S, A and B by the wallet's current grade (``traders.latest_grade``); a C, D, F
        or ungraded wallet is never listed here and appears only inside ``scan.wallet_count``. A count here will not
        match GET /api/v1/positions for the same market, and the cohort is only one of three reasons: /positions reads
        the ``wallet_positions`` mirror rather than this live provider scan, and without a ``wallet`` its ``min_size``
        defaults to 100 USD, so it drops the smaller legs this route keeps. Read a difference as all three, never as a
        grade count. This is current state and takes no as-of parameter: the roster is at most 60 s old over a provider
        walk at most 180 s old (an answer with no wallet at all, at most an hour), and ``scan.fetched_at`` is the only
        timestamp on it. For a point-in-time roster, snapshot this route yourself on your own schedule; the one frozen
        roster the API serves is ``display_holders`` on GET /api/v1/pick-of-the-day, for that pick's market and backed
        side at publication.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            outcome: Keep holders netting one side. ``all`` (default) lists both.
            min_grade: Narrow within the graded cohort: ``S`` keeps S, ``A`` keeps S and A, ``B`` (default) keeps S, A
                and B. ``C``, ``D`` and ``F`` are rejected with 400: the route lists the S/A/B cohort only. The cohort
                is the wallet's current grade (``traders.latest_grade``), so no value here reaches a C, D, F or ungraded
                holder; those are counted only in ``scan.wallet_count``. ``min_grade=D`` on GET /api/v1/positions does
                return C and D, which is one of the three reasons the two routes' counts differ for the same market.
            limit: Maximum holders per page. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from the previous response's next_cursor. New cursors carry an absolute
                next offset bound to normalized condition_id, outcome and effective min_grade, so limit can change
                without skipping or repeating rows on the same roster. Different market/filter bindings return 400
                bad_request with param=cursor; omitted filters match all/B and mkt_-prefixed IDs match their raw
                condition_id. Page-only cursors from before 2026-10-02 are no longer accepted and return 400 bad_request
                with param=cursor; restart without a cursor. A cursor remains valid across roster refreshes, which can
                still repeat or skip holders as the live roster changes.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/holders"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[
                param[OutcomeGetMarketHoldersOrStr | None]("outcome", outcome),
                param[MinGradeVariantEjgovvOrStr | None]("min_grade", min_grade),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketHoldersResponse],
            error_mapper=get_market_holders_error_mapper,
            request_options=request_options,
        )

    def get_market_intel(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketIntelResponse, GetMarketIntelErrorBody]:
        """Deprecated since #16312: use GET /api/v1/market/{condition_id}/flow, which serves the same body under object
        market_flow. This path stays live until its sunset on 2027-02-01 (#29351), keeps object market_intel, and
        answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code
        endpoint_retired. One market's flow and top positions: the signed flow of every tracked large trade in the
        window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell volumes, and the
        top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/intel"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[param[TimeframeOrStr | None]("timeframe", timeframe)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketIntelResponse],
            error_mapper=get_market_intel_error_mapper,
            request_options=request_options,
        )

    def get_market_snapshot(
        self,
        condition_id: str,
        *,
        expand: list[Expand0XinsiderComMarketsApiOrStr] | None = None,
        expand_query: list[ExpandGetMarketSnapshotOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketSnapshotResponse, GetMarketSnapshotErrorBody]:
        """Provider-first market card snapshot with canonical identity, outcome labels, cached top-of-book when
        available, liquidity, live sports context, and explicit freshness/unavailable states.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            expand: Backward-compatible alias for expand. Repeatable: trust.
            expand_query: Include trust metadata for current_price and spread_bps. Repeatable: trust.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/snapshot"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[
                param[list[Expand0XinsiderComMarketsApiOrStr] | None]("expand[]", expand),
                param[list[ExpandGetMarketSnapshotOrStr] | None]("expand", expand_query),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketSnapshotResponse],
            error_mapper=get_market_snapshot_error_mapper,
            request_options=request_options,
        )

    def list_pre_game_side_observations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPreGameSideObservationsErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports/pre-game-side-observations"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=list_pre_game_side_observations_error_mapper,
            request_options=request_options,
        )

    def list_pre_game_sides(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPreGameSidesErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports/pre-game-sides"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=list_pre_game_sides_error_mapper,
            request_options=request_options,
        )

    def list_sharp_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsSharpMoneyFlowsResponse, ListSharpMoneyFlowsErrorBody]:
        """Canonical path for ranked sharp-money flows; /api/v1/markets/smart-money-flows remains live as a deprecated
        byte-identical alias of it. Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow
        over a requested timeframe. Use this discovery endpoint to answer where sharp money is flowing before drilling
        into a specific market with /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor
        carrying the first-page as_of timestamp, normalized effective filters, ranking revision and aggregate collection
        revision; a changed filter or collection returns ``cursor_expired`` so callers request the first page again.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/sharp-money-flows"),
            query_params=[
                param[TimeframeOrStr | None]("timeframe", timeframe),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("category", category),
                param[PlatformAllOrStr | None]("platform", platform),
                param[MinGradeCOrStr | None]("min_grade", min_grade),
                param[DirectionOrStr | None]("direction", direction),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketsSharpMoneyFlowsResponse],
            error_mapper=list_sharp_money_flows_error_mapper,
            request_options=request_options,
        )

    def list_smart_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsSmartMoneyFlowsResponse, ListSmartMoneyFlowsErrorBody]:
        """Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow over a requested timeframe.
        Use this discovery endpoint to answer where sharp money is flowing before drilling into a specific market with
        /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor carrying the first-page as_of
        timestamp, normalized effective filters, ranking revision and aggregate collection revision; a changed filter or
        collection returns ``cursor_expired`` so callers request the first page again. Deprecated alias of GET
        /api/v1/markets/sharp-money-flows, kept live until its sunset on 2027-02-01 (#29351); every response carries
        ``Deprecation: @1783276950`` (RFC 9745, 2026-07-05T18:42:30Z) and a ``Link`` to the successor
        (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027
        00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/smart-money-flows"),
            query_params=[
                param[TimeframeOrStr | None]("timeframe", timeframe),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("category", category),
                param[PlatformAllOrStr | None]("platform", platform),
                param[MinGradeCOrStr | None]("min_grade", min_grade),
                param[DirectionOrStr | None]("direction", direction),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketsSmartMoneyFlowsResponse],
            error_mapper=list_smart_money_flows_error_mapper,
            request_options=request_options,
        )

    def list_sports_edge_observations(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSportsEdgeObservationsErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports-edge-observations"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=list_sports_edge_observations_error_mapper,
            request_options=request_options,
        )

    def list_sports_edge_signals(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSportsEdgeSignalsErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports-edge-signals"),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=list_sports_edge_signals_error_mapper,
            request_options=request_options,
        )

    def search_markets(
        self,
        q: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsSearchResponse, SearchMarketsErrorBody]:
        """Search prediction markets by keyword. Returns representative market matches with status, category, and
        platform metadata. Cursor pagination advances over grouped market results rather than raw sub-market rows.
        Returns sports and esports markets only (#27411).

        Args:
            q: Search query. Must be 1-512 characters before whitespace trimming and non-empty after trimming.
            limit: Maximum number of matching markets to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            category: Filter by category. Sports and esports only (#27411): a category outside them returns 400
                bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/search"),
            query_params=[
                param[str]("q", q),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[StatusActiveAllOrStr | None]("status", status),
                param[str | None]("category", category),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1MarketsSearchResponse],
            error_mapper=search_markets_error_mapper,
            request_options=request_options,
        )


class AsyncMarketsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_market_flow(
        self,
        body: ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsFlowBatchResponse, BatchGetMarketFlowErrorBody]:
        """Returns each market's flow and top positions for 1-25 raw provider condition_id values. Results preserve
        request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before
        execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search or explore.

        Args:
            body: Batch market-flow request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/markets/flow/batch"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketsFlowBatchResponse],
            error_mapper=batch_get_market_flow_error_mapper,
            request_options=request_options,
        )

    async def batch_get_market_intel(
        self,
        body: ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsIntelBatchResponse, BatchGetMarketIntelErrorBody]:
        """Deprecated since #16312: use POST /api/v1/markets/flow/batch, which returns the same items under object
        market_flow_batch. This path stays live until its sunset on 2027-02-01 (#29351), keeps object
        market_intel_batch, and answers with Deprecation, Sunset and successor Link headers; from that date it answers
        410 Gone with error.code endpoint_retired. Returns each market's flow and top positions for 1-25 raw provider
        condition_id values. Results preserve request order, duplicate inputs return duplicate rows, and each item is
        charged one batch item unit before execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search
        or explore.

        Args:
            body: Batch market-intelligence request. Supply 1-25 condition IDs and an optional shared timeframe.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/markets/intel/batch"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketsIntelBatchResponse],
            error_mapper=batch_get_market_intel_error_mapper,
            request_options=request_options,
        )

    async def explore_markets(
        self,
        *,
        category: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        platform: Platform0XinsiderComMarketsApiOrStr | None = Platform0XinsiderComMarketsApi.POLYMARKET,
        sort: Sort0XinsiderComMarketsApiOrStr | None = Sort0XinsiderComMarketsApi.TRENDING,
        cursor: str | None = None,
        limit: int | None = 24,
        q: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsExploreResponse, ExploreMarketsErrorBody]:
        """Browse whale-active titled markets with category, platform, status, and keyword filters. Explore is
        Polymarket-only: the platform parameter is accepted for backward-compatibility but every request returns
        Polymarket markets. Paginates visible discovery entries rather than raw market rows, returns live
        category/platform facets alongside grouped event clusters or standalone markets, and includes total on the first
        page only. Each grouped event contains at most 12 markets, retaining the selected representative within that
        cap. Categories come straight from provider metadata (Polymarket Gamma) and facets are flat value/label/count
        rows. Returns sports and esports markets only (#27411).

        Args:
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Facet values are returned as the canonical bucket. Sports and esports only (#27411): a category
                outside them returns 400 bad_request with param category and names the accepted buckets.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            platform: Filter by source platform. Explore is Polymarket-only; polymarket is the only supported value and
                the parameter is accepted for backward-compatibility but does not change the result set.
            sort: Sort order for the discovery feed. ``large_trades`` ranks by large-trade activity; ``whales`` is its
                deprecated spelling and selects the same order until its sunset on 2027-02-01 (#29352); from then it
                answers 400 bad_request.
            cursor: Opaque pagination cursor from the previous response.
            limit: Page size. Out-of-range values are clamped to 1..48.
            q: Keyword search against market titles. At most 64 characters before whitespace trimming.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/explore"),
            query_params=[
                param[str | None]("category", category),
                param[StatusActiveAllOrStr | None]("status", status),
                param[Platform0XinsiderComMarketsApiOrStr | None]("platform", platform),
                param[Sort0XinsiderComMarketsApiOrStr | None]("sort", sort),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("q", q),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketsExploreResponse],
            error_mapper=explore_markets_error_mapper,
            request_options=request_options,
        )

    async def get_edge_hunter(
        self,
        *,
        view: ViewOrStr | None = View.BOARD,
        category: str | None = None,
        cohort: CohortGetEdgeHunterOrStr | None = None,
        admission: AdmissionGetEdgeHunterOrStr | None = None,
        min_grade: MinGradeVariantEjgovvOrStr | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        horizon_hours: int | None = None,
        kind: KindSportsOrStr | None = None,
        sports: list[str] | None = None,
        leagues: list[str] | None = None,
        market_types: list[str] | None = None,
        condition_ids: list[str] | None = None,
        event_slugs: list[str] | None = None,
        series_slugs: list[str] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1EdgeHunterResponse, GetEdgeHunterErrorBody]:
        """Max-only canonical Edge Hunter API with board, signals and observations views. An active Pro credential
        receives 403 forbidden with reason max_plan_required. Default board admission and ordering remain compatible: B
        grade floor, 30-row cap, 48-hour kickoff horizon, full Max projection and both current outcome quotes. Board
        outcomes include nullable token_id; the full signal includes nullable backed token_id, ranked_at copied from the
        frozen signal_created_at, and the existing aggregate category_skill evidence. Quote ts/validated_at and
        metadata_updated_at retain their separate meanings; none is wallet entry cost. Board quotes read verified
        display-price and websocket caches only, with no inline provider request or request-triggered REST refresh.
        Uncached outcomes remain null; retained quotes keep their original observation clock and existing retention
        bound. Board category, min_grade and limit are configurable; horizon clamps 1..48 and cap clamps 1..30. total
        counts selected admitted rows before the cap. Signals exposes full ranked records and category-skill/source
        evidence with default B grade floor, 12-hour horizon (clamp 1..48), page limit 20 (clamp 1..100) and cursor.
        Observations requires wider_holder, in_play or emerging_pile and retains full records, verified token IDs,
        midpoint price marks, holder/provider/directional clocks, snapshot_as_of, degraded, degradation_reasons,
        coverage and source-generation/category funnel evidence. Required degradation_reasons records each operational
        cause with canonical sport or null for generation-wide evidence, and is empty only for a healthy generation. For
        sports and esports reads, the first four coverage counts stay global across cohort/category/selectors;
        selected_observations counts matching rows before pagination and returned_observations equals data.length. An
        unmappable legacy category retains its zero-work empty generation with all coverage counts zero and no
        degradation reasons, without reading the all-sports cache. Intentional capacity_limited input, the one-page
        holder bound (holder_scan_complete=false, counted in coverage.incomplete_holder_markets) and
        board_upcoming_status=not_configured do not by themselves degrade a generation. Reconciled terminals prove
        accounting, not complete holder coverage. Observation horizon stays 48 hours with 12-hour in-play kickoff
        lookback and 30-second live snapshot ceiling. In-play additionally requires a coherent nonfuture original
        live-source clock no older than 30 seconds at publication and every served reuse; compute and missed-pass grace
        never renew that clock. Provider-confirmed live membership is observed independently of rendered scores, quotes
        and holder enrichment. UI refresh-marker expiry or score invalidation alone does not invalidate a separately
        observed provider membership. Explicit provider-source invalidation or an invalid, incomplete, future, expired
        or missing source remains unavailable. When one scheduled observation refresh misses its deadline, other cohorts
        may keep serving the last snapshot for up to 45 more seconds, with its age in meta.cache_age_s and its
        completion time in snapshot_as_of; a second missed refresh in a row returns 503 read_model_warming. An expired
        in-play source returns 503 read_model_warming even within generation grace. Funnel diagnostics describe the
        warmed generation/category accounting rather than the selected league/type/ID input census.
        admission=most_held_48h with cohort=wider_holder opts in to the most-held selection instead of the default one:
        per sport, up to 8 markets kicking off within 48 hours, most graded holders first, then volume, then soonest
        kickoff, at most 4 per event, recomputed every refresh; every row carries admitted_by most_held_48h, the
        response echoes admission, and funnel, coverage and degradation describe that selection.

        Args:
            view: Response mode. board preserves the full quoted board; signals exposes ranked records and category
                evidence; observations exposes cohort measurements and accountable funnel evidence. Defaults to board.
            category: Legacy canonical bucket alias, now accepted in every view. Provider aliases canonicalize: NFL
                reaches Football and EPL reaches Soccer. Use leagues for a league-specific selection. An unmappable
                non-sport category returns an empty result and echoes category non_sport. Combines with other selection
                axes using AND.
            cohort: Required for view=observations; wider_holder, in_play or emerging_pile. Rejected for board and
                signals. wider_holder covers pregame markets that view=signals does not list at its widest selection
                (horizon_hours=48, min_grade=B, no selector), so until kickoff a market is read in one view or the
                other. A market view=signals lists leaves wider_holder as primary_slate_candidate, and is a wider_holder
                candidate again in the first refresh after view=signals stops listing it; signals_as_of names the
                view=signals snapshot each refresh read. Each refresh evaluates at most 8 markets per sport and cohort,
                wider_holder by soonest kickoff (most graded holders first among equal kickoffs) and in_play by most
                graded holders, so a market among a sport's 8 soonest stays evaluated until its game starts.
                wider_holder also evaluates up to 8 more markets per sport that kick off within 24 hours, most graded
                holders first, so the most-held markets appear up to a day before kickoff. Each of these keeps its place
                in later refreshes until its game starts while its holder page still shows a card or could not be read,
                so a more-held market waits for a free place instead of displacing it. Each row's admitted_by names its
                place, most_held or soonest_kickoff. The rest count in coverage.capacity_limited_markets. Emerging pile
                is a wider-holder projection with sharp_pct in [0.75,0.85), complete holder scans and future kickoff,
                not an independent population or arrival history.
            admission: Opt-in admission rule for view=observations with cohort=wider_holder; rejected for every other
                view and cohort. most_held_48h returns the most-held selection instead of the default one: per sport, up
                to 8 wider_holder markets kicking off within 48 hours, most graded holders first, then most volume, then
                soonest kickoff, at most 4 per event. It is recomputed every refresh and keeps no place, so a more-held
                market displaces a less-held one; markets view=signals lists stay excluded. Every row carries
                admitted_by most_held_48h, including a market the default selection also evaluates, and the response
                echoes admission. funnel, coverage, degraded and degradation_reasons describe this selection: a
                wider_holder candidate it did not take counts as capacity_limited. Its markets that no default place
                covers are read after every default market, at most once per 10 minutes, so a row can rest on a holder
                page up to 15 minutes old (holder_snapshot_at). Omit for the default selection. Cursors and ETags bind
                it.
            min_grade: Board and signals: S, A or B, default B. Requires a piled-side holder at the selected grade floor
                or better, without removing other holders. Rejected for observations.
            limit: Board row cap defaults to 30 and clamps integer values to 1..30; total counts selected admitted rows
                before the cap. Signals and observations page size defaults to 20 and clamps to 1..100.
            cursor: Opaque canonical Edge Hunter cursor from next_cursor. Bound to view, every normalized selection
                axis, grade/horizon where applicable, source snapshot and ordering; observations also bind cohort,
                admission and emerging cutoff. Changed selections or replaced snapshots return cursor_expired. Rejected
                in board.
            horizon_hours: Kickoff window for board (default 48) or signals (default 12). Integer values clamp to 1..48.
                Rejected for observations, whose pre-game universe is fixed at 48 hours with a 12-hour in-play kickoff
                lookback.
            kind: All views: sports excludes the Esports bucket; esports selects only Esports. Omit for both. Combines
                with other selections using AND. Selected reads echo normalized selection and require frozen metadata
                readiness.
            sports: Canonical sport buckets, including Esports and Table Tennis, matched case-insensitively. Unknown
                names and league aliases such as NFL are rejected in sports; use category for legacy bucket aliases or
                leagues for exact league selection. Omission covers every sport admitted by the selected view. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            leagues: Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or
                valorant. Known wire/tag aliases normalize; other provider keys match exact lowercase identity. This is
                separate from category: category=NFL selects Football, while leagues=nfl selects NFL only. Read
                market_context.league for authoritative values. All views. Repeat this query key or put comma-separated
                values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before
                deduplication. Values within this axis match OR; different selected axes match AND. An empty selection
                is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and
                ETags.
            market_types: Exact provider sports_market_type values. This is an open provider taxonomy, distinct from
                exact market IDs. Read market_context.market_type; missing selected metadata excludes the row. All
                views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and
                deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR;
                different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or
                advanced pagination and is bound to advanced cursors and ETags.
            condition_ids: Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases
                normalize to raw IDs. Unknown well-formed IDs return an empty result. All views. Repeat this query key
                or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100
                supplied values before deduplication. Values within this axis match OR; different selected axes match
                AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound
                to advanced cursors and ETags.
            event_slugs: Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix
                guessing. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            series_slugs: Exact provider series slugs. Read market_context.series_slug; a missing selected series
                excludes the row. All views. Repeat this query key or put comma-separated values inside a value. Values
                normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this
                axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the
                board cap or advanced pagination and is bound to advanced cursors and ETags.
            x_query_validation: Set to strict to reject unsupported query names. By default, unknown query names are
                ignored and reported in X-Query-Ignored.
            if_none_match: Conditional validator for view=signals or view=observations only. A semantic match returns
                304 with no body. The default board does not emit ETag or return 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/edge-hunter"),
            query_params=[
                param[ViewOrStr | None]("view", view),
                param[str | None]("category", category),
                param[CohortGetEdgeHunterOrStr | None]("cohort", cohort),
                param[AdmissionGetEdgeHunterOrStr | None]("admission", admission),
                param[MinGradeVariantEjgovvOrStr | None]("min_grade", min_grade),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[int | None]("horizon_hours", horizon_hours),
                param[KindSportsOrStr | None]("kind", kind),
                param[list[str] | None]("sports", sports),
                param[list[str] | None]("leagues", leagues),
                param[list[str] | None]("market_types", market_types),
                param[list[str] | None]("condition_ids", condition_ids),
                param[list[str] | None]("event_slugs", event_slugs),
                param[list[str] | None]("series_slugs", series_slugs),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1EdgeHunterResponse],
            error_mapper=get_edge_hunter_error_mapper,
            request_options=request_options,
        )

    async def get_market_candles(
        self,
        condition_id: str,
        *,
        resolution: ResolutionGetMarketCandlesOrStr | None = ResolutionGetMarketCandles._1D,
        from_: int | None = None,
        to: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketCandlesResponse, GetMarketCandlesErrorBody]:
        """Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the
        Polymarket CLOB prices-history series (the same series the market-detail chart renders; covers open and resolved
        markets). Because the stored data is daily, a 1d bucket typically carries one point so its open/high/low/close
        all equal that day's close; 1w aggregates real OHLC across the observed daily closes. No intraday fidelity is
        fabricated. Query field names and recognized values are URL-decoded; duplicate recognized fields use the last
        value and unknown fields are ignored. When both bounds are present, from must be less than or equal to to;
        malformed or inverted bounds answer 400.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            resolution: Bucketing granularity. 1d aggregates by UTC calendar day, 1w by ISO week (Monday 00:00 UTC
                start). Defaults to 1d.
            from_: Exclusive lower bound as a URL-decoded unix timestamp in seconds; points at or before this timestamp
                are omitted (the underlying daily snapshot read filters bucket_start > from). If to is also present,
                from must be less than or equal to to. Note: for resolution=1w a surviving mid-week point can yield a
                weekly candle whose t (Monday 00:00 UTC) precedes from.
            to: Inclusive upper bound as a URL-decoded unix timestamp in seconds; points after this timestamp are
                omitted. If from is also present, from must be less than or equal to to.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/candles"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[
                param[ResolutionGetMarketCandlesOrStr | None]("resolution", resolution),
                param[int | None]("from", from_),
                param[int | None]("to", to),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketCandlesResponse],
            error_mapper=get_market_candles_error_mapper,
            request_options=request_options,
        )

    async def get_market_context_markdown(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, GetMarketContextMarkdownErrorBody]:
        """Authenticated, self-contained Polymarket market evidence document. Renders the same typed data as the market
        snapshot with trust included: identity, outcome labels and tokens, cached quotes, liquidity, live sports, and
        per-source freshness or unavailable reasons. Provider text is encoded as indented JSON data. Accepts raw or
        mkt_-prefixed condition IDs. Unknown markets return 404. No ETag or conditional requests; use the snapshot JSON
        route for those.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/context.md"),
            path_params=[param[str]("condition_id", condition_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_text_decoder[str],
            error_mapper=get_market_context_markdown_error_mapper,
            request_options=request_options,
        )

    async def get_market_flow(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketFlowResponse, GetMarketFlowErrorBody]:
        """Canonical since #16312; GET /api/v1/market/{condition_id}/intel is its deprecated alias and serves the same
        body under object market_intel. One market's flow and top positions: the signed flow of every tracked large
        trade in the window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell
        volumes, and the top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/flow"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[param[TimeframeOrStr | None]("timeframe", timeframe)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketFlowResponse],
            error_mapper=get_market_flow_error_mapper,
            request_options=request_options,
        )

    async def get_market_holders(
        self,
        condition_id: str,
        *,
        outcome: OutcomeGetMarketHoldersOrStr | None = OutcomeGetMarketHolders.ALL,
        min_grade: MinGradeVariantEjgovvOrStr | None = MinGradeVariantEjgovv.B,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketHoldersResponse, GetMarketHoldersErrorBody]:
        """The graded holder roster of one market, the list a Pick of the Day shows for its market, for any Polymarket
        market: every S/A/B wallet with open shares on either outcome, from a complete provider holder scan, each with
        its shares, Polymarket's own currentValue for the leg, its grade, its win record in the market's category, and
        its badges. Both outcomes are listed; a wallet holding both is listed once on its net side. Ordered by
        current_value_usd DESC, then shares DESC, then address. The roster is computed at most once a minute per market
        and shared by every caller; a page is cut from that roster, so paging is cheap and ``total`` is exact. An answer
        whose scan saw no wallet at all (``scan.wallet_count`` 0), on an open market before its end date, is kept for up
        to an hour while no trade in that market is seen after the scan; ``meta.cache_age_s`` gives its age. The route
        never widens past the graded cohort: ``scan.wallet_count`` reports every wallet the walk saw, graded or not. An
        incomplete, unstable or failed scan is a 503 with Retry-After, never a shorter list. Cold reads are shared per
        account (#28752): a request for a market with no cached roster and no cached complete scan walks Polymarket, and
        an account may start 6 such walks a minute, in bursts of up to 400. Over that share the answer is 429
        rate_limited with error.reason cold_read_limited and Retry-After, and nothing is walked; a market whose roster
        or scan is cached, including one another caller just read, still answers and spends no share. A complete scan in
        which no S, A or B wallet holds either outcome is a 200 with an empty holders list and zero totals; retrying
        cannot change it. The cohort is S, A and B by the wallet's current grade (``traders.latest_grade``); a C, D, F
        or ungraded wallet is never listed here and appears only inside ``scan.wallet_count``. A count here will not
        match GET /api/v1/positions for the same market, and the cohort is only one of three reasons: /positions reads
        the ``wallet_positions`` mirror rather than this live provider scan, and without a ``wallet`` its ``min_size``
        defaults to 100 USD, so it drops the smaller legs this route keeps. Read a difference as all three, never as a
        grade count. This is current state and takes no as-of parameter: the roster is at most 60 s old over a provider
        walk at most 180 s old (an answer with no wallet at all, at most an hour), and ``scan.fetched_at`` is the only
        timestamp on it. For a point-in-time roster, snapshot this route yourself on your own schedule; the one frozen
        roster the API serves is ``display_holders`` on GET /api/v1/pick-of-the-day, for that pick's market and backed
        side at publication.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            outcome: Keep holders netting one side. ``all`` (default) lists both.
            min_grade: Narrow within the graded cohort: ``S`` keeps S, ``A`` keeps S and A, ``B`` (default) keeps S, A
                and B. ``C``, ``D`` and ``F`` are rejected with 400: the route lists the S/A/B cohort only. The cohort
                is the wallet's current grade (``traders.latest_grade``), so no value here reaches a C, D, F or ungraded
                holder; those are counted only in ``scan.wallet_count``. ``min_grade=D`` on GET /api/v1/positions does
                return C and D, which is one of the three reasons the two routes' counts differ for the same market.
            limit: Maximum holders per page. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from the previous response's next_cursor. New cursors carry an absolute
                next offset bound to normalized condition_id, outcome and effective min_grade, so limit can change
                without skipping or repeating rows on the same roster. Different market/filter bindings return 400
                bad_request with param=cursor; omitted filters match all/B and mkt_-prefixed IDs match their raw
                condition_id. Page-only cursors from before 2026-10-02 are no longer accepted and return 400 bad_request
                with param=cursor; restart without a cursor. A cursor remains valid across roster refreshes, which can
                still repeat or skip holders as the live roster changes.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/holders"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[
                param[OutcomeGetMarketHoldersOrStr | None]("outcome", outcome),
                param[MinGradeVariantEjgovvOrStr | None]("min_grade", min_grade),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketHoldersResponse],
            error_mapper=get_market_holders_error_mapper,
            request_options=request_options,
        )

    async def get_market_intel(
        self,
        condition_id: str,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketIntelResponse, GetMarketIntelErrorBody]:
        """Deprecated since #16312: use GET /api/v1/market/{condition_id}/flow, which serves the same body under object
        market_flow. This path stays live until its sunset on 2027-02-01 (#29351), keeps object market_intel, and
        answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code
        endpoint_retired. One market's flow and top positions: the signed flow of every tracked large trade in the
        window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell volumes, and the
        top five graded trader positions.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses.
            timeframe: Lookback window for whale flow aggregation.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/intel"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[param[TimeframeOrStr | None]("timeframe", timeframe)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketIntelResponse],
            error_mapper=get_market_intel_error_mapper,
            request_options=request_options,
        )

    async def get_market_snapshot(
        self,
        condition_id: str,
        *,
        expand: list[Expand0XinsiderComMarketsApiOrStr] | None = None,
        expand_query: list[ExpandGetMarketSnapshotOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketSnapshotResponse, GetMarketSnapshotErrorBody]:
        """Provider-first market card snapshot with canonical identity, outcome labels, cached top-of-book when
        available, liquidity, live sports context, and explicit freshness/unavailable states.

        Args:
            condition_id: Market condition ID. Accepts the raw provider-backed condition_id returned by
                /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1
                responses.
            expand: Backward-compatible alias for expand. Repeatable: trust.
            expand_query: Include trust metadata for current_price and spread_bps. Repeatable: trust.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/market/{condition_id}/snapshot"),
            path_params=[param[str]("condition_id", condition_id)],
            query_params=[
                param[list[Expand0XinsiderComMarketsApiOrStr] | None]("expand[]", expand),
                param[list[ExpandGetMarketSnapshotOrStr] | None]("expand", expand_query),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketSnapshotResponse],
            error_mapper=get_market_snapshot_error_mapper,
            request_options=request_options,
        )

    async def list_pre_game_side_observations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPreGameSideObservationsErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports/pre-game-side-observations"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=list_pre_game_side_observations_error_mapper,
            request_options=request_options,
        )

    async def list_pre_game_sides(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPreGameSidesErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports/pre-game-sides"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=list_pre_game_sides_error_mapper,
            request_options=request_options,
        )

    async def list_sharp_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsSharpMoneyFlowsResponse, ListSharpMoneyFlowsErrorBody]:
        """Canonical path for ranked sharp-money flows; /api/v1/markets/smart-money-flows remains live as a deprecated
        byte-identical alias of it. Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow
        over a requested timeframe. Use this discovery endpoint to answer where sharp money is flowing before drilling
        into a specific market with /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor
        carrying the first-page as_of timestamp, normalized effective filters, ranking revision and aggregate collection
        revision; a changed filter or collection returns ``cursor_expired`` so callers request the first page again.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/sharp-money-flows"),
            query_params=[
                param[TimeframeOrStr | None]("timeframe", timeframe),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("category", category),
                param[PlatformAllOrStr | None]("platform", platform),
                param[MinGradeCOrStr | None]("min_grade", min_grade),
                param[DirectionOrStr | None]("direction", direction),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketsSharpMoneyFlowsResponse],
            error_mapper=list_sharp_money_flows_error_mapper,
            request_options=request_options,
        )

    async def list_smart_money_flows(
        self,
        *,
        timeframe: TimeframeOrStr | None = Timeframe._24H,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        platform: PlatformAllOrStr | None = PlatformAll.ALL,
        min_grade: MinGradeCOrStr | None = MinGradeC.B,
        direction: DirectionOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsSmartMoneyFlowsResponse, ListSmartMoneyFlowsErrorBody]:
        """Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow over a requested timeframe.
        Use this discovery endpoint to answer where sharp money is flowing before drilling into a specific market with
        /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor carrying the first-page as_of
        timestamp, normalized effective filters, ranking revision and aggregate collection revision; a changed filter or
        collection returns ``cursor_expired`` so callers request the first page again. Deprecated alias of GET
        /api/v1/markets/sharp-money-flows, kept live until its sunset on 2027-02-01 (#29351); every response carries
        ``Deprecation: @1783276950`` (RFC 9745, 2026-07-05T18:42:30Z) and a ``Link`` to the successor
        (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027
        00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            timeframe: Lookback window for grade-filtered whale flow aggregation.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp,
                normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute
                net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page
                again.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            platform: Filter by source platform. all is a request-side no-op.
            min_grade: Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders
                are excluded.
            direction: Optional post-aggregate flow direction filter.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/smart-money-flows"),
            query_params=[
                param[TimeframeOrStr | None]("timeframe", timeframe),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("category", category),
                param[PlatformAllOrStr | None]("platform", platform),
                param[MinGradeCOrStr | None]("min_grade", min_grade),
                param[DirectionOrStr | None]("direction", direction),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketsSmartMoneyFlowsResponse],
            error_mapper=list_smart_money_flows_error_mapper,
            request_options=request_options,
        )

    async def list_sports_edge_observations(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSportsEdgeObservationsErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities.
        Restart pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports-edge-observations"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=list_sports_edge_observations_error_mapper,
            request_options=request_options,
        )

    async def list_sports_edge_signals(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListSportsEdgeSignalsErrorBody]:
        """Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET
        /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart
        pagination at page one; retired route cursors cannot be reused.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/sports-edge-signals"),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=list_sports_edge_signals_error_mapper,
            request_options=request_options,
        )

    async def search_markets(
        self,
        q: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        status: StatusActiveAllOrStr | None = StatusActiveAll.ALL,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1MarketsSearchResponse, SearchMarketsErrorBody]:
        """Search prediction markets by keyword. Returns representative market matches with status, category, and
        platform metadata. Cursor pagination advances over grouped market results rather than raw sub-market rows.
        Returns sports and esports markets only (#27411).

        Args:
            q: Search query. Must be 1-512 characters before whitespace trimming and non-empty after trimming.
            limit: Maximum number of matching markets to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            status: Filter by market status. A market is closed once Polymarket has closed trading or it has resolved,
                and active otherwise; all returns both.
            category: Filter by category. Sports and esports only (#27411): a category outside them returns 400
                bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/markets/search"),
            query_params=[
                param[str]("q", q),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[StatusActiveAllOrStr | None]("status", status),
                param[str | None]("category", category),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1MarketsSearchResponse],
            error_mapper=search_markets_error_mapper,
            request_options=request_options,
        )
