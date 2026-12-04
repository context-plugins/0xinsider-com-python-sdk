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
from ..errors.list_large_positions_error import ListLargePositionsErrorBody, list_large_positions_error_mapper
from ..models.api_v1_large_positions_response import ApiV1LargePositionsResponse
from ..models.enums.min_grade import MinGradeOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class LargePositions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LargePositionsWithRawResponse(client, server, auth)

    def list_large_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        condition_id: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LargePositionsResponse:
        """Returns the largest current open positions from graded traders, value-descending, with opaque cursor
        pagination. This is a change-detection feed, not a holder list: a row needs a current value of at least 50,000
        USD and a live detection in the last 24 hours, so a wallet that holds a market without moving is not listed. For
        every graded holder of one market use GET /api/v1/market/{condition_id}/holders. Polymarket-only by design: the
        large-positions scanner filters platform = 'polymarket' (backend/crates/large-positions/src/scanner.rs), so only
        Polymarket rows are scanned and an unknown condition_id filter returns an empty list (never fabricated rows).
        Sports and esports markets only (#27305): a position on a market outside product scope is not listed; a
        condition_id naming one returns 404 not_found with error.reason=market_out_of_scope, and a category outside
        sports and esports returns 400 bad_request with param=category. The teaser cap that the internal product UI
        applies to anonymous viewers does not apply here: the API key already proves an active Pro subscription (wire
        tier ``insider``), so authed API callers get full access.

        Args:
            limit: Maximum number of large positions to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from a previous response.
            min_size: Minimum position value in USD. Raises the feed's own floor of 50,000 USD; a smaller value does not
                lower it.
            category: One RFC 4180 CSV record of exact current provider-backed market_canonical.category values. Legacy
                unquoted lists such as NBA,WNBA remain valid; values containing commas, quotes, or newlines are
                CSV-quoted. Matching is case-insensitive. Malformed quoted input fails closed as one unknown exact
                category. A value outside sports and esports returns 400 bad_request with param=category (#27305), as on
                GET /api/v1/markets/explore.
            min_grade: Minimum trader grade. Matched against the trader.grade each row returns, the wallet's current
                grade, so every row listed shows a grade at or above this floor.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                (round-trips a value from a list response). Must be 0x followed by 64 hexadecimal characters after any
                mkt_ prefix is stripped; any other value returns 400. Polymarket-only; an unknown but well-formed id
                returns []. A market outside sports and esports returns 404 not_found with
                error.reason=market_out_of_scope (#27305).
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Large positions list

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27305): condition_id names a real market outside product scope --
                0xinsider serves sports and esports markets only. This is terminal: stop requesting this market. It
                carries error.code="not_found". An unknown but well-formed condition_id is not a 404: it returns []. The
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
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_large_positions(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                category=category,
                min_grade=min_grade,
                condition_id=condition_id,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LargePositionsWithRawResponse:
        return self._with_raw_response


class AsyncLargePositions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLargePositionsWithRawResponse(client, server, auth)

    async def list_large_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        condition_id: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LargePositionsResponse:
        """Returns the largest current open positions from graded traders, value-descending, with opaque cursor
        pagination. This is a change-detection feed, not a holder list: a row needs a current value of at least 50,000
        USD and a live detection in the last 24 hours, so a wallet that holds a market without moving is not listed. For
        every graded holder of one market use GET /api/v1/market/{condition_id}/holders. Polymarket-only by design: the
        large-positions scanner filters platform = 'polymarket' (backend/crates/large-positions/src/scanner.rs), so only
        Polymarket rows are scanned and an unknown condition_id filter returns an empty list (never fabricated rows).
        Sports and esports markets only (#27305): a position on a market outside product scope is not listed; a
        condition_id naming one returns 404 not_found with error.reason=market_out_of_scope, and a category outside
        sports and esports returns 400 bad_request with param=category. The teaser cap that the internal product UI
        applies to anonymous viewers does not apply here: the API key already proves an active Pro subscription (wire
        tier ``insider``), so authed API callers get full access.

        Args:
            limit: Maximum number of large positions to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from a previous response.
            min_size: Minimum position value in USD. Raises the feed's own floor of 50,000 USD; a smaller value does not
                lower it.
            category: One RFC 4180 CSV record of exact current provider-backed market_canonical.category values. Legacy
                unquoted lists such as NBA,WNBA remain valid; values containing commas, quotes, or newlines are
                CSV-quoted. Matching is case-insensitive. Malformed quoted input fails closed as one unknown exact
                category. A value outside sports and esports returns 400 bad_request with param=category (#27305), as on
                GET /api/v1/markets/explore.
            min_grade: Minimum trader grade. Matched against the trader.grade each row returns, the wallet's current
                grade, so every row listed shows a grade at or above this floor.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                (round-trips a value from a list response). Must be 0x followed by 64 hexadecimal characters after any
                mkt_ prefix is stripped; any other value returns 400. Polymarket-only; an unknown but well-formed id
                returns []. A market outside sports and esports returns 404 not_found with
                error.reason=market_out_of_scope (#27305).
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Large positions list

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27305): condition_id names a real market outside product scope --
                0xinsider serves sports and esports markets only. This is terminal: stop requesting this market. It
                carries error.code="not_found". An unknown but well-formed condition_id is not a 404: it returns []. The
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
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_large_positions(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                category=category,
                min_grade=min_grade,
                condition_id=condition_id,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLargePositionsWithRawResponse:
        return self._with_raw_response


class LargePositionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_large_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        condition_id: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargePositionsResponse, ListLargePositionsErrorBody]:
        """Returns the largest current open positions from graded traders, value-descending, with opaque cursor
        pagination. This is a change-detection feed, not a holder list: a row needs a current value of at least 50,000
        USD and a live detection in the last 24 hours, so a wallet that holds a market without moving is not listed. For
        every graded holder of one market use GET /api/v1/market/{condition_id}/holders. Polymarket-only by design: the
        large-positions scanner filters platform = 'polymarket' (backend/crates/large-positions/src/scanner.rs), so only
        Polymarket rows are scanned and an unknown condition_id filter returns an empty list (never fabricated rows).
        Sports and esports markets only (#27305): a position on a market outside product scope is not listed; a
        condition_id naming one returns 404 not_found with error.reason=market_out_of_scope, and a category outside
        sports and esports returns 400 bad_request with param=category. The teaser cap that the internal product UI
        applies to anonymous viewers does not apply here: the API key already proves an active Pro subscription (wire
        tier ``insider``), so authed API callers get full access.

        Args:
            limit: Maximum number of large positions to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from a previous response.
            min_size: Minimum position value in USD. Raises the feed's own floor of 50,000 USD; a smaller value does not
                lower it.
            category: One RFC 4180 CSV record of exact current provider-backed market_canonical.category values. Legacy
                unquoted lists such as NBA,WNBA remain valid; values containing commas, quotes, or newlines are
                CSV-quoted. Matching is case-insensitive. Malformed quoted input fails closed as one unknown exact
                category. A value outside sports and esports returns 400 bad_request with param=category (#27305), as on
                GET /api/v1/markets/explore.
            min_grade: Minimum trader grade. Matched against the trader.grade each row returns, the wallet's current
                grade, so every row listed shows a grade at or above this floor.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                (round-trips a value from a list response). Must be 0x followed by 64 hexadecimal characters after any
                mkt_ prefix is stripped; any other value returns 400. Polymarket-only; an unknown but well-formed id
                returns []. A market outside sports and esports returns 404 not_found with
                error.reason=market_out_of_scope (#27305).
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
            url_template=self._server.default("/api/v1/large-positions"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[str | None]("condition_id", condition_id),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LargePositionsResponse],
            error_mapper=list_large_positions_error_mapper,
            request_options=request_options,
        )


class AsyncLargePositionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_large_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        condition_id: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargePositionsResponse, ListLargePositionsErrorBody]:
        """Returns the largest current open positions from graded traders, value-descending, with opaque cursor
        pagination. This is a change-detection feed, not a holder list: a row needs a current value of at least 50,000
        USD and a live detection in the last 24 hours, so a wallet that holds a market without moving is not listed. For
        every graded holder of one market use GET /api/v1/market/{condition_id}/holders. Polymarket-only by design: the
        large-positions scanner filters platform = 'polymarket' (backend/crates/large-positions/src/scanner.rs), so only
        Polymarket rows are scanned and an unknown condition_id filter returns an empty list (never fabricated rows).
        Sports and esports markets only (#27305): a position on a market outside product scope is not listed; a
        condition_id naming one returns 404 not_found with error.reason=market_out_of_scope, and a category outside
        sports and esports returns 400 bad_request with param=category. The teaser cap that the internal product UI
        applies to anonymous viewers does not apply here: the API key already proves an active Pro subscription (wire
        tier ``insider``), so authed API callers get full access.

        Args:
            limit: Maximum number of large positions to return. Out-of-range values are clamped to 1..100.
            cursor: Opaque pagination cursor from a previous response.
            min_size: Minimum position value in USD. Raises the feed's own floor of 50,000 USD; a smaller value does not
                lower it.
            category: One RFC 4180 CSV record of exact current provider-backed market_canonical.category values. Legacy
                unquoted lists such as NBA,WNBA remain valid; values containing commas, quotes, or newlines are
                CSV-quoted. Matching is case-insensitive. Malformed quoted input fails closed as one unknown exact
                category. A value outside sports and esports returns 400 bad_request with param=category (#27305), as on
                GET /api/v1/markets/explore.
            min_grade: Minimum trader grade. Matched against the trader.grade each row returns, the wallet's current
                grade, so every row listed shows a grade at or above this floor.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                (round-trips a value from a list response). Must be 0x followed by 64 hexadecimal characters after any
                mkt_ prefix is stripped; any other value returns 400. Polymarket-only; an unknown but well-formed id
                returns []. A market outside sports and esports returns 404 not_found with
                error.reason=market_out_of_scope (#27305).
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
            url_template=self._server.default("/api/v1/large-positions"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[str | None]("condition_id", condition_id),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LargePositionsResponse],
            error_mapper=list_large_positions_error_mapper,
            request_options=request_options,
        )
