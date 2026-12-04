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
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_game_error import GetGameErrorBody, get_game_error_mapper
from ..errors.list_games_error import ListGamesErrorBody, list_games_error_mapper
from ..models.api_v1_games_response import ApiV1GamesResponse
from ..models.api_v1_games_response_get_game import ApiV1GamesResponseGetGame
from ..models.enums.status0_xinsider_com_games_api import Status0XinsiderComGamesApiOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Games:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GamesWithRawResponse(client, server, auth)

    def get_game(
        self,
        event_slug: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1GamesResponseGetGame:
        """The same game object GET /api/v1/games returns, for one event_slug, including soccer 1X2 home, draw and away
        market sides and draw_offered. The slug is the identity the live_sports_updated webhook pulse carries, so a
        receiver can read the full game straight from a pulse. A slug outside the published coverage returns 404,
        including a real Polymarket event in a sport this deployment does not serve; GET /api/v1/games names what is
        covered.

        Args:
            event_slug: The game's event slug, for example nfl-buf-nyj-2026-09-22. Matched case-insensitively.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One covered game

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied No covered game has that event_slug. GET /api/v1/games
                lists what is covered; coverage.sports and coverage.leagues say which sports and leagues this deployment
                serves. The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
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
                X-Request-Id. Unexpected server error Temporarily unavailable. error.reason=read_model_warming means the
                sports board supply did not answer this read; Retry-After is 5 seconds. The authenticated rate limiter
                being unavailable answers the same status with its own per-process cooldown. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_game(
                event_slug,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_games(
        self,
        *,
        sport: str | None = None,
        league: str | None = None,
        status: Status0XinsiderComGamesApiOrStr | None = None,
        starts_after: RFC3339DateTime | None = None,
        starts_before: RFC3339DateTime | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1GamesResponse:
        """One coherent game view per row: both sides with their provider ids and live scores, the UTC kickoff, the
        provider's own status, the esports series format, and every linked Polymarket market with its condition id and
        outcome token ids. Built from the same provider-first live and upcoming projections the site's sports boards
        use, so a request pays no provider fan-out of its own. Ordered by kickoff, then by event_slug; games whose
        kickoff the provider has not published sort last. coverage names the sports and leagues this deployment serves
        and any scope whose source was unavailable for the read, so an empty page is never ambiguous. A sport or status
        outside the published vocabulary returns an empty page rather than a 400. Carries the board's existing
        competitor-bound provider moneyline price state by default, with an observation clock and explicit incomplete or
        invalid state. It does not fetch another provider endpoint. Soccer 1X2 moneylines retain independent YES legs
        classified as home, draw and away; draw_offered is true when a classified draw leg is included. Sharp-money
        splits and holder identities remain on their own gated routes.

        Args:
            sport: Canonical sport bucket, case-insensitive, with - and _ read as a space: table-tennis and Table Tennis
                are the same bucket. Omit for every covered sport. A bucket this deployment does not serve returns an
                empty page.
            league: League tag, case-insensitive, as coverage.leagues spells it: nfl, epl, cs2, euroleague. EuroLeague
                games use sport=Basketball and league=euroleague. Omit for every league inside the selected sports.
            status: Keep only games in this state. A value outside the enum returns an empty page.
            starts_after: RFC 3339 instant. Keep only games whose kickoff is at or after it. Games with no published
                kickoff are excluded whenever either bound is set.
            starts_before: RFC 3339 instant. Keep only games whose kickoff is at or before it. Must be at or after
                starts_after.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque gms_v1_ cursor from next_cursor. It pins the page position (kickoff and event_slug), not a
                snapshot: the catalog is live, so a game added or removed between pages moves with it. A cursor this
                endpoint did not issue returns 400 with error.param=cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A page of covered games with the deployment's published coverage

        Raises:
            ApiError: Bad request. error.param names the parameter: limit outside 1-100 or not an integer, starts_after
                or starts_before that is not an RFC 3339 instant, starts_after later than starts_before, or a cursor
                this endpoint did not issue. An unknown sport or status is not a 400; it returns an empty page. Missing
                or invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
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
                meta.request_id equal to X-Request-Id. Unexpected server error Temporarily unavailable.
                error.reason=read_model_warming means the sports board supply did not answer this read; Retry-After is 5
                seconds and the next read normally succeeds. The authenticated rate limiter being unavailable answers
                the same status with its own per-process cooldown. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_games(
                sport=sport,
                league=league,
                status=status,
                starts_after=starts_after,
                starts_before=starts_before,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> GamesWithRawResponse:
        return self._with_raw_response


class AsyncGames:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGamesWithRawResponse(client, server, auth)

    async def get_game(
        self,
        event_slug: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1GamesResponseGetGame:
        """The same game object GET /api/v1/games returns, for one event_slug, including soccer 1X2 home, draw and away
        market sides and draw_offered. The slug is the identity the live_sports_updated webhook pulse carries, so a
        receiver can read the full game straight from a pulse. A slug outside the published coverage returns 404,
        including a real Polymarket event in a sport this deployment does not serve; GET /api/v1/games names what is
        covered.

        Args:
            event_slug: The game's event slug, for example nfl-buf-nyj-2026-09-22. Matched case-insensitively.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            One covered game

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied No covered game has that event_slug. GET /api/v1/games
                lists what is covered; coverage.sports and coverage.leagues say which sports and leagues this deployment
                serves. The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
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
                X-Request-Id. Unexpected server error Temporarily unavailable. error.reason=read_model_warming means the
                sports board supply did not answer this read; Retry-After is 5 seconds. The authenticated rate limiter
                being unavailable answers the same status with its own per-process cooldown. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_game(
                event_slug,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_games(
        self,
        *,
        sport: str | None = None,
        league: str | None = None,
        status: Status0XinsiderComGamesApiOrStr | None = None,
        starts_after: RFC3339DateTime | None = None,
        starts_before: RFC3339DateTime | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1GamesResponse:
        """One coherent game view per row: both sides with their provider ids and live scores, the UTC kickoff, the
        provider's own status, the esports series format, and every linked Polymarket market with its condition id and
        outcome token ids. Built from the same provider-first live and upcoming projections the site's sports boards
        use, so a request pays no provider fan-out of its own. Ordered by kickoff, then by event_slug; games whose
        kickoff the provider has not published sort last. coverage names the sports and leagues this deployment serves
        and any scope whose source was unavailable for the read, so an empty page is never ambiguous. A sport or status
        outside the published vocabulary returns an empty page rather than a 400. Carries the board's existing
        competitor-bound provider moneyline price state by default, with an observation clock and explicit incomplete or
        invalid state. It does not fetch another provider endpoint. Soccer 1X2 moneylines retain independent YES legs
        classified as home, draw and away; draw_offered is true when a classified draw leg is included. Sharp-money
        splits and holder identities remain on their own gated routes.

        Args:
            sport: Canonical sport bucket, case-insensitive, with - and _ read as a space: table-tennis and Table Tennis
                are the same bucket. Omit for every covered sport. A bucket this deployment does not serve returns an
                empty page.
            league: League tag, case-insensitive, as coverage.leagues spells it: nfl, epl, cs2, euroleague. EuroLeague
                games use sport=Basketball and league=euroleague. Omit for every league inside the selected sports.
            status: Keep only games in this state. A value outside the enum returns an empty page.
            starts_after: RFC 3339 instant. Keep only games whose kickoff is at or after it. Games with no published
                kickoff are excluded whenever either bound is set.
            starts_before: RFC 3339 instant. Keep only games whose kickoff is at or before it. Must be at or after
                starts_after.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque gms_v1_ cursor from next_cursor. It pins the page position (kickoff and event_slug), not a
                snapshot: the catalog is live, so a game added or removed between pages moves with it. A cursor this
                endpoint did not issue returns 400 with error.param=cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A page of covered games with the deployment's published coverage

        Raises:
            ApiError: Bad request. error.param names the parameter: limit outside 1-100 or not an integer, starts_after
                or starts_before that is not an RFC 3339 instant, starts_after later than starts_before, or a cursor
                this endpoint did not issue. An unknown sport or status is not a 400; it returns an empty page. Missing
                or invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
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
                meta.request_id equal to X-Request-Id. Unexpected server error Temporarily unavailable.
                error.reason=read_model_warming means the sports board supply did not answer this read; Retry-After is 5
                seconds and the next read normally succeeds. The authenticated rate limiter being unavailable answers
                the same status with its own per-process cooldown. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_games(
                sport=sport,
                league=league,
                status=status,
                starts_after=starts_after,
                starts_before=starts_before,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGamesWithRawResponse:
        return self._with_raw_response


class GamesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_game(
        self,
        event_slug: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1GamesResponseGetGame, GetGameErrorBody]:
        """The same game object GET /api/v1/games returns, for one event_slug, including soccer 1X2 home, draw and away
        market sides and draw_offered. The slug is the identity the live_sports_updated webhook pulse carries, so a
        receiver can read the full game straight from a pulse. A slug outside the published coverage returns 404,
        including a real Polymarket event in a sport this deployment does not serve; GET /api/v1/games names what is
        covered.

        Args:
            event_slug: The game's event slug, for example nfl-buf-nyj-2026-09-22. Matched case-insensitively.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/games/{event_slug}"),
            path_params=[param[str]("event_slug", event_slug)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1GamesResponseGetGame],
            error_mapper=get_game_error_mapper,
            request_options=request_options,
        )

    def list_games(
        self,
        *,
        sport: str | None = None,
        league: str | None = None,
        status: Status0XinsiderComGamesApiOrStr | None = None,
        starts_after: RFC3339DateTime | None = None,
        starts_before: RFC3339DateTime | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1GamesResponse, ListGamesErrorBody]:
        """One coherent game view per row: both sides with their provider ids and live scores, the UTC kickoff, the
        provider's own status, the esports series format, and every linked Polymarket market with its condition id and
        outcome token ids. Built from the same provider-first live and upcoming projections the site's sports boards
        use, so a request pays no provider fan-out of its own. Ordered by kickoff, then by event_slug; games whose
        kickoff the provider has not published sort last. coverage names the sports and leagues this deployment serves
        and any scope whose source was unavailable for the read, so an empty page is never ambiguous. A sport or status
        outside the published vocabulary returns an empty page rather than a 400. Carries the board's existing
        competitor-bound provider moneyline price state by default, with an observation clock and explicit incomplete or
        invalid state. It does not fetch another provider endpoint. Soccer 1X2 moneylines retain independent YES legs
        classified as home, draw and away; draw_offered is true when a classified draw leg is included. Sharp-money
        splits and holder identities remain on their own gated routes.

        Args:
            sport: Canonical sport bucket, case-insensitive, with - and _ read as a space: table-tennis and Table Tennis
                are the same bucket. Omit for every covered sport. A bucket this deployment does not serve returns an
                empty page.
            league: League tag, case-insensitive, as coverage.leagues spells it: nfl, epl, cs2, euroleague. EuroLeague
                games use sport=Basketball and league=euroleague. Omit for every league inside the selected sports.
            status: Keep only games in this state. A value outside the enum returns an empty page.
            starts_after: RFC 3339 instant. Keep only games whose kickoff is at or after it. Games with no published
                kickoff are excluded whenever either bound is set.
            starts_before: RFC 3339 instant. Keep only games whose kickoff is at or before it. Must be at or after
                starts_after.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque gms_v1_ cursor from next_cursor. It pins the page position (kickoff and event_slug), not a
                snapshot: the catalog is live, so a game added or removed between pages moves with it. A cursor this
                endpoint did not issue returns 400 with error.param=cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/games"),
            query_params=[
                param[str | None]("sport", sport),
                param[str | None]("league", league),
                param[Status0XinsiderComGamesApiOrStr | None]("status", status),
                param[RFC3339DateTime | None]("starts_after", starts_after),
                param[RFC3339DateTime | None]("starts_before", starts_before),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1GamesResponse],
            error_mapper=list_games_error_mapper,
            request_options=request_options,
        )


class AsyncGamesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_game(
        self,
        event_slug: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1GamesResponseGetGame, GetGameErrorBody]:
        """The same game object GET /api/v1/games returns, for one event_slug, including soccer 1X2 home, draw and away
        market sides and draw_offered. The slug is the identity the live_sports_updated webhook pulse carries, so a
        receiver can read the full game straight from a pulse. A slug outside the published coverage returns 404,
        including a real Polymarket event in a sport this deployment does not serve; GET /api/v1/games names what is
        covered.

        Args:
            event_slug: The game's event slug, for example nfl-buf-nyj-2026-09-22. Matched case-insensitively.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/games/{event_slug}"),
            path_params=[param[str]("event_slug", event_slug)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1GamesResponseGetGame],
            error_mapper=get_game_error_mapper,
            request_options=request_options,
        )

    async def list_games(
        self,
        *,
        sport: str | None = None,
        league: str | None = None,
        status: Status0XinsiderComGamesApiOrStr | None = None,
        starts_after: RFC3339DateTime | None = None,
        starts_before: RFC3339DateTime | None = None,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1GamesResponse, ListGamesErrorBody]:
        """One coherent game view per row: both sides with their provider ids and live scores, the UTC kickoff, the
        provider's own status, the esports series format, and every linked Polymarket market with its condition id and
        outcome token ids. Built from the same provider-first live and upcoming projections the site's sports boards
        use, so a request pays no provider fan-out of its own. Ordered by kickoff, then by event_slug; games whose
        kickoff the provider has not published sort last. coverage names the sports and leagues this deployment serves
        and any scope whose source was unavailable for the read, so an empty page is never ambiguous. A sport or status
        outside the published vocabulary returns an empty page rather than a 400. Carries the board's existing
        competitor-bound provider moneyline price state by default, with an observation clock and explicit incomplete or
        invalid state. It does not fetch another provider endpoint. Soccer 1X2 moneylines retain independent YES legs
        classified as home, draw and away; draw_offered is true when a classified draw leg is included. Sharp-money
        splits and holder identities remain on their own gated routes.

        Args:
            sport: Canonical sport bucket, case-insensitive, with - and _ read as a space: table-tennis and Table Tennis
                are the same bucket. Omit for every covered sport. A bucket this deployment does not serve returns an
                empty page.
            league: League tag, case-insensitive, as coverage.leagues spells it: nfl, epl, cs2, euroleague. EuroLeague
                games use sport=Basketball and league=euroleague. Omit for every league inside the selected sports.
            status: Keep only games in this state. A value outside the enum returns an empty page.
            starts_after: RFC 3339 instant. Keep only games whose kickoff is at or after it. Games with no published
                kickoff are excluded whenever either bound is set.
            starts_before: RFC 3339 instant. Keep only games whose kickoff is at or before it. Must be at or after
                starts_after.
            limit: Page size. Out-of-range values are clamped to 1..100.
            cursor: Opaque gms_v1_ cursor from next_cursor. It pins the page position (kickoff and event_slug), not a
                snapshot: the catalog is live, so a game added or removed between pages moves with it. A cursor this
                endpoint did not issue returns 400 with error.param=cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET using a weak semantic ETag from an earlier response. A matching payload
                returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt
                but unchanged catalog still revalidates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/games"),
            query_params=[
                param[str | None]("sport", sport),
                param[str | None]("league", league),
                param[Status0XinsiderComGamesApiOrStr | None]("status", status),
                param[RFC3339DateTime | None]("starts_after", starts_after),
                param[RFC3339DateTime | None]("starts_before", starts_before),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1GamesResponse],
            error_mapper=list_games_error_mapper,
            request_options=request_options,
        )
