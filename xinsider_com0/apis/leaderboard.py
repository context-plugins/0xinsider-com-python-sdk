from __future__ import annotations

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
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_leaderboard_error import ListLeaderboardErrorBody, list_leaderboard_error_mapper
from ..errors.list_trending_wallets_error import ListTrendingWalletsErrorBody, list_trending_wallets_error_mapper
from ..models.api_v1_leaderboard_response import ApiV1LeaderboardResponse
from ..models.api_v1_leaderboard_trending_response import ApiV1LeaderboardTrendingResponse
from ..models.enums.strategy import StrategyOrStr
from ..models.enums.window0_xinsider_com_leaderboard_api import (
    Window0XinsiderComLeaderboardApi,
    Window0XinsiderComLeaderboardApiOrStr,
)
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Leaderboard:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LeaderboardWithRawResponse(client, server, auth)

    def list_leaderboard(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        strategy: StrategyOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LeaderboardResponse:
        """Returns ranked traders (grades S/A/B) sorted by score descending. Supports cursor pagination and optional
        category/strategy filters.

        Args:
            limit: Maximum number of ranked traders to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque lbv1_ pagination cursor from a prior response. It binds the finite score/address boundary to
                the committed leaderboard generation and the effective category/strategy filters; legacy, malformed,
                non-finite, and unsupported-version cursors are rejected.
            category: Filter by category: a sport or esports bucket. Values are matched to canonical category buckets:
                league values fold into their sport (NBA and NCAAB into Basketball, NFL into Football). Mapped buckets
                are case-insensitive; passthrough buckets (Cricket, Sports) match case-sensitively against the
                provider-native bucket key, so use exact casing. Sports and esports only (#27306): a category outside
                them returns 400 bad_request with param category and names the accepted buckets.
            strategy: Filter by observed trading style. Current styles: two_sided, category_focused, high_activity,
                diversified, mixed, unclassified. Current styles count the wallet's sports and esports markets only. The
                ten archetype keys retired on 2026-10-01 (accumulator, algo_trader, arbitrageur, directional,
                event_driven, market_maker, momentum, scalper, speculator, swing_trader) are still accepted and match no
                wallet. Style describes recorded behavior; grade measures performance.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked trader list

        Raises:
            ApiError: Bad request. On this cursor-paginated route, error.reason=cursor_expired with error.param=cursor
                means the committed ranking generation or category/strategy identity changed. Discard accumulated rows,
                request the first page again, and continue with its next_cursor. There is no retry delay. Without
                error.reason, inspect error.param and error.message for an ordinary malformed request. Missing or
                invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The handler did not answer inside the server's 30-second timeout.
                error.code is request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a
                mutation it carries neither, because the request may have completed on the server: check its state
                before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit exceeded. Three
                independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every
                authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only
                tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the
                endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or
                without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max,
                reserved before any item is executed. A batch with N requested items costs N item units, including
                duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max,
                which is the most item work a key can buy through the request limiter at all: a caller may spend their
                plan's entire request minute on full 25-item batches without the item budget being what stops them. The
                REQUEST budget is the effective ceiling, and batching is never the more expensive choice. The item
                budget can still deny at a sliding-window boundary (both counters carry the previous window forward with
                a floor, and the item counter runs 25x the request counter), so honor a 429 from either. Over-quota
                batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset
                before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000
                authenticated requests per UTC calendar month. Over the plan's included requests: with pay as you go on,
                the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the included allowance
                (2,000,000 requests for Pro); without it, from October 1, 2026, the next request answers 429
                rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's reset.
                Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not counted.
                X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of
                next month) are on every response a route answers for a counted request, on the monthly-quota 429, and
                on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other refusal or
                failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP
                message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every
                caller behind one address and counted before authentication, on every route. A 429 from it carries
                error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained
                over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a
                request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_leaderboard(
                limit=limit,
                cursor=cursor,
                category=category,
                strategy=strategy,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_trending_wallets(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        window: Window0XinsiderComLeaderboardApiOrStr | None = Window0XinsiderComLeaderboardApi._7D,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LeaderboardTrendingResponse:
        """Returns wallets ranked by Polymarket weekly/monthly P&L (Polymarket-only discovery), with opaque page-cursor
        pagination. trending_pnl_usd and the by-PNL row order come from Polymarket's canonical leaderboard
        (data-api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL), not a locally summed realized-leaf
        total. Each row also carries window volume, distinct markets, grade, hot-streak tier, and daily_pnl_series: the
        wallet's sports and esports realized P&L on each UTC day of the window, with daily_pnl_series_status ready or
        pending (pending: the series is empty and never means zero). It leaves out non-sports markets, so it does not
        sum to trending_pnl_usd. The response comes from a retained Redis board: meta.cached is true, and
        meta.cache_age_s reports the original board age when known (omitted when unknown). A backend read of a board at
        least 120 seconds old attempts a detached refresh; after a quiet spell a product board may be up to a day old.
        HTTP freshness ends at 120 seconds; max-age plus stale-while-revalidate cannot exceed the remaining original
        retention. Unknown age grants no cache window. A true cold read returns 503 (warming, retry-after), never a
        fabricated ranking. Polymarket-only: the read model filters platform = 'polymarket'. Cursors are bound to the
        effective limit, window and ranked-board generation; a changed board or request scope returns 400 with
        error.reason=cursor_expired, and legacy page-only cursors must restart from page one.

        Args:
            limit: Polymarket's weekly leaderboard caps the ranked set at 50 wallets; requests above 50 still return at
                most 50. Out-of-range values are clamped to 1..50.
            cursor: Opaque pagination cursor from a previous response, bound to its effective limit, window and
                ranked-board generation. A changed board or request scope returns error.reason=cursor_expired; legacy
                page-only cursors must restart from page one.
            window: Trailing window.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trending wallets list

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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. On this route a 503
                has TWO distinct causes; branch on error.reason. (1) error.reason="read_model_warming": the requested
                endpoint cannot serve its read model yet. Exact causes are endpoint-specific and can include a cold or
                contended refresh or a dependency that prevented refresh; consult that endpoint's contract and do not
                infer dependency health from this shared reason. This is endpoint-local unavailability, not rate
                limiting: retry only this route after Retry-After (or error.retry_at), and do not feed it into a
                rate-limit backoff shared with other endpoints. (2) no error.reason: the Redis-backed authenticated rate
                limiter is unavailable and the middleware failed closed; Retry-After is the seconds until it probes
                Redis again. Both carry error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be
                split per cause) and X-Request-Id -- which is why error.reason, not error.code, is the discriminator.
                ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_trending_wallets(
                limit=limit,
                cursor=cursor,
                window=window,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LeaderboardWithRawResponse:
        return self._with_raw_response


class AsyncLeaderboard:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLeaderboardWithRawResponse(client, server, auth)

    async def list_leaderboard(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        strategy: StrategyOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LeaderboardResponse:
        """Returns ranked traders (grades S/A/B) sorted by score descending. Supports cursor pagination and optional
        category/strategy filters.

        Args:
            limit: Maximum number of ranked traders to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque lbv1_ pagination cursor from a prior response. It binds the finite score/address boundary to
                the committed leaderboard generation and the effective category/strategy filters; legacy, malformed,
                non-finite, and unsupported-version cursors are rejected.
            category: Filter by category: a sport or esports bucket. Values are matched to canonical category buckets:
                league values fold into their sport (NBA and NCAAB into Basketball, NFL into Football). Mapped buckets
                are case-insensitive; passthrough buckets (Cricket, Sports) match case-sensitively against the
                provider-native bucket key, so use exact casing. Sports and esports only (#27306): a category outside
                them returns 400 bad_request with param category and names the accepted buckets.
            strategy: Filter by observed trading style. Current styles: two_sided, category_focused, high_activity,
                diversified, mixed, unclassified. Current styles count the wallet's sports and esports markets only. The
                ten archetype keys retired on 2026-10-01 (accumulator, algo_trader, arbitrageur, directional,
                event_driven, market_maker, momentum, scalper, speculator, swing_trader) are still accepted and match no
                wallet. Style describes recorded behavior; grade measures performance.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ranked trader list

        Raises:
            ApiError: Bad request. On this cursor-paginated route, error.reason=cursor_expired with error.param=cursor
                means the committed ranking generation or category/strategy identity changed. Discard accumulated rows,
                request the first page again, and continue with its next_cursor. There is no retry delay. Without
                error.reason, inspect error.param and error.message for an ordinary malformed request. Missing or
                invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The handler did not answer inside the server's 30-second timeout.
                error.code is request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a
                mutation it carries neither, because the request may have completed on the server: check its state
                before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit exceeded. Three
                independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every
                authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only
                tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the
                endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or
                without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max,
                reserved before any item is executed. A batch with N requested items costs N item units, including
                duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max,
                which is the most item work a key can buy through the request limiter at all: a caller may spend their
                plan's entire request minute on full 25-item batches without the item budget being what stops them. The
                REQUEST budget is the effective ceiling, and batching is never the more expensive choice. The item
                budget can still deny at a sliding-window boundary (both counters carry the previous window forward with
                a floor, and the item counter runs 25x the request counter), so honor a 429 from either. Over-quota
                batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset
                before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000
                authenticated requests per UTC calendar month. Over the plan's included requests: with pay as you go on,
                the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the included allowance
                (2,000,000 requests for Pro); without it, from October 1, 2026, the next request answers 429
                rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's reset.
                Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not counted.
                X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of
                next month) are on every response a route answers for a counted request, on the monthly-quota 429, and
                on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other refusal or
                failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP
                message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every
                caller behind one address and counted before authentication, on every route. A 429 from it carries
                error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained
                over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a
                request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_leaderboard(
                limit=limit,
                cursor=cursor,
                category=category,
                strategy=strategy,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_trending_wallets(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        window: Window0XinsiderComLeaderboardApiOrStr | None = Window0XinsiderComLeaderboardApi._7D,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LeaderboardTrendingResponse:
        """Returns wallets ranked by Polymarket weekly/monthly P&L (Polymarket-only discovery), with opaque page-cursor
        pagination. trending_pnl_usd and the by-PNL row order come from Polymarket's canonical leaderboard
        (data-api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL), not a locally summed realized-leaf
        total. Each row also carries window volume, distinct markets, grade, hot-streak tier, and daily_pnl_series: the
        wallet's sports and esports realized P&L on each UTC day of the window, with daily_pnl_series_status ready or
        pending (pending: the series is empty and never means zero). It leaves out non-sports markets, so it does not
        sum to trending_pnl_usd. The response comes from a retained Redis board: meta.cached is true, and
        meta.cache_age_s reports the original board age when known (omitted when unknown). A backend read of a board at
        least 120 seconds old attempts a detached refresh; after a quiet spell a product board may be up to a day old.
        HTTP freshness ends at 120 seconds; max-age plus stale-while-revalidate cannot exceed the remaining original
        retention. Unknown age grants no cache window. A true cold read returns 503 (warming, retry-after), never a
        fabricated ranking. Polymarket-only: the read model filters platform = 'polymarket'. Cursors are bound to the
        effective limit, window and ranked-board generation; a changed board or request scope returns 400 with
        error.reason=cursor_expired, and legacy page-only cursors must restart from page one.

        Args:
            limit: Polymarket's weekly leaderboard caps the ranked set at 50 wallets; requests above 50 still return at
                most 50. Out-of-range values are clamped to 1..50.
            cursor: Opaque pagination cursor from a previous response, bound to its effective limit, window and
                ranked-board generation. A changed board or request scope returns error.reason=cursor_expired; legacy
                page-only cursors must restart from page one.
            window: Trailing window.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trending wallets list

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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. On this route a 503
                has TWO distinct causes; branch on error.reason. (1) error.reason="read_model_warming": the requested
                endpoint cannot serve its read model yet. Exact causes are endpoint-specific and can include a cold or
                contended refresh or a dependency that prevented refresh; consult that endpoint's contract and do not
                infer dependency health from this shared reason. This is endpoint-local unavailability, not rate
                limiting: retry only this route after Retry-After (or error.retry_at), and do not feed it into a
                rate-limit backoff shared with other endpoints. (2) no error.reason: the Redis-backed authenticated rate
                limiter is unavailable and the middleware failed closed; Retry-After is the seconds until it probes
                Redis again. Both carry error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be
                split per cause) and X-Request-Id -- which is why error.reason, not error.code, is the discriminator.
                ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_trending_wallets(
                limit=limit,
                cursor=cursor,
                window=window,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLeaderboardWithRawResponse:
        return self._with_raw_response


class LeaderboardWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_leaderboard(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        strategy: StrategyOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LeaderboardResponse, ListLeaderboardErrorBody]:
        """Returns ranked traders (grades S/A/B) sorted by score descending. Supports cursor pagination and optional
        category/strategy filters.

        Args:
            limit: Maximum number of ranked traders to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque lbv1_ pagination cursor from a prior response. It binds the finite score/address boundary to
                the committed leaderboard generation and the effective category/strategy filters; legacy, malformed,
                non-finite, and unsupported-version cursors are rejected.
            category: Filter by category: a sport or esports bucket. Values are matched to canonical category buckets:
                league values fold into their sport (NBA and NCAAB into Basketball, NFL into Football). Mapped buckets
                are case-insensitive; passthrough buckets (Cricket, Sports) match case-sensitively against the
                provider-native bucket key, so use exact casing. Sports and esports only (#27306): a category outside
                them returns 400 bad_request with param category and names the accepted buckets.
            strategy: Filter by observed trading style. Current styles: two_sided, category_focused, high_activity,
                diversified, mixed, unclassified. Current styles count the wallet's sports and esports markets only. The
                ten archetype keys retired on 2026-10-01 (accumulator, algo_trader, arbitrageur, directional,
                event_driven, market_maker, momentum, scalper, speculator, swing_trader) are still accepted and match no
                wallet. Style describes recorded behavior; grade measures performance.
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
            url_template=self._server.default("/api/v1/leaderboard"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("category", category),
                param[StrategyOrStr | None]("strategy", strategy),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LeaderboardResponse],
            error_mapper=list_leaderboard_error_mapper,
            request_options=request_options,
        )

    def list_trending_wallets(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        window: Window0XinsiderComLeaderboardApiOrStr | None = Window0XinsiderComLeaderboardApi._7D,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LeaderboardTrendingResponse, ListTrendingWalletsErrorBody]:
        """Returns wallets ranked by Polymarket weekly/monthly P&L (Polymarket-only discovery), with opaque page-cursor
        pagination. trending_pnl_usd and the by-PNL row order come from Polymarket's canonical leaderboard
        (data-api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL), not a locally summed realized-leaf
        total. Each row also carries window volume, distinct markets, grade, hot-streak tier, and daily_pnl_series: the
        wallet's sports and esports realized P&L on each UTC day of the window, with daily_pnl_series_status ready or
        pending (pending: the series is empty and never means zero). It leaves out non-sports markets, so it does not
        sum to trending_pnl_usd. The response comes from a retained Redis board: meta.cached is true, and
        meta.cache_age_s reports the original board age when known (omitted when unknown). A backend read of a board at
        least 120 seconds old attempts a detached refresh; after a quiet spell a product board may be up to a day old.
        HTTP freshness ends at 120 seconds; max-age plus stale-while-revalidate cannot exceed the remaining original
        retention. Unknown age grants no cache window. A true cold read returns 503 (warming, retry-after), never a
        fabricated ranking. Polymarket-only: the read model filters platform = 'polymarket'. Cursors are bound to the
        effective limit, window and ranked-board generation; a changed board or request scope returns 400 with
        error.reason=cursor_expired, and legacy page-only cursors must restart from page one.

        Args:
            limit: Polymarket's weekly leaderboard caps the ranked set at 50 wallets; requests above 50 still return at
                most 50. Out-of-range values are clamped to 1..50.
            cursor: Opaque pagination cursor from a previous response, bound to its effective limit, window and
                ranked-board generation. A changed board or request scope returns error.reason=cursor_expired; legacy
                page-only cursors must restart from page one.
            window: Trailing window.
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
            url_template=self._server.default("/api/v1/leaderboard/trending"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[Window0XinsiderComLeaderboardApiOrStr | None]("window", window),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LeaderboardTrendingResponse],
            error_mapper=list_trending_wallets_error_mapper,
            request_options=request_options,
        )


class AsyncLeaderboardWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_leaderboard(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        category: str | None = None,
        strategy: StrategyOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LeaderboardResponse, ListLeaderboardErrorBody]:
        """Returns ranked traders (grades S/A/B) sorted by score descending. Supports cursor pagination and optional
        category/strategy filters.

        Args:
            limit: Maximum number of ranked traders to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque lbv1_ pagination cursor from a prior response. It binds the finite score/address boundary to
                the committed leaderboard generation and the effective category/strategy filters; legacy, malformed,
                non-finite, and unsupported-version cursors are rejected.
            category: Filter by category: a sport or esports bucket. Values are matched to canonical category buckets:
                league values fold into their sport (NBA and NCAAB into Basketball, NFL into Football). Mapped buckets
                are case-insensitive; passthrough buckets (Cricket, Sports) match case-sensitively against the
                provider-native bucket key, so use exact casing. Sports and esports only (#27306): a category outside
                them returns 400 bad_request with param category and names the accepted buckets.
            strategy: Filter by observed trading style. Current styles: two_sided, category_focused, high_activity,
                diversified, mixed, unclassified. Current styles count the wallet's sports and esports markets only. The
                ten archetype keys retired on 2026-10-01 (accumulator, algo_trader, arbitrageur, directional,
                event_driven, market_maker, momentum, scalper, speculator, swing_trader) are still accepted and match no
                wallet. Style describes recorded behavior; grade measures performance.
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
            url_template=self._server.default("/api/v1/leaderboard"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[str | None]("category", category),
                param[StrategyOrStr | None]("strategy", strategy),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LeaderboardResponse],
            error_mapper=list_leaderboard_error_mapper,
            request_options=request_options,
        )

    async def list_trending_wallets(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        window: Window0XinsiderComLeaderboardApiOrStr | None = Window0XinsiderComLeaderboardApi._7D,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LeaderboardTrendingResponse, ListTrendingWalletsErrorBody]:
        """Returns wallets ranked by Polymarket weekly/monthly P&L (Polymarket-only discovery), with opaque page-cursor
        pagination. trending_pnl_usd and the by-PNL row order come from Polymarket's canonical leaderboard
        (data-api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL), not a locally summed realized-leaf
        total. Each row also carries window volume, distinct markets, grade, hot-streak tier, and daily_pnl_series: the
        wallet's sports and esports realized P&L on each UTC day of the window, with daily_pnl_series_status ready or
        pending (pending: the series is empty and never means zero). It leaves out non-sports markets, so it does not
        sum to trending_pnl_usd. The response comes from a retained Redis board: meta.cached is true, and
        meta.cache_age_s reports the original board age when known (omitted when unknown). A backend read of a board at
        least 120 seconds old attempts a detached refresh; after a quiet spell a product board may be up to a day old.
        HTTP freshness ends at 120 seconds; max-age plus stale-while-revalidate cannot exceed the remaining original
        retention. Unknown age grants no cache window. A true cold read returns 503 (warming, retry-after), never a
        fabricated ranking. Polymarket-only: the read model filters platform = 'polymarket'. Cursors are bound to the
        effective limit, window and ranked-board generation; a changed board or request scope returns 400 with
        error.reason=cursor_expired, and legacy page-only cursors must restart from page one.

        Args:
            limit: Polymarket's weekly leaderboard caps the ranked set at 50 wallets; requests above 50 still return at
                most 50. Out-of-range values are clamped to 1..50.
            cursor: Opaque pagination cursor from a previous response, bound to its effective limit, window and
                ranked-board generation. A changed board or request scope returns error.reason=cursor_expired; legacy
                page-only cursors must restart from page one.
            window: Trailing window.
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
            url_template=self._server.default("/api/v1/leaderboard/trending"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[Window0XinsiderComLeaderboardApiOrStr | None]("window", window),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LeaderboardTrendingResponse],
            error_mapper=list_trending_wallets_error_mapper,
            request_options=request_options,
        )
