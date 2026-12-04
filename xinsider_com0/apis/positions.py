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
from ..errors.list_positions_error import ListPositionsErrorBody, list_positions_error_mapper
from ..models.api_v1_positions_response import ApiV1PositionsResponse
from ..models.enums.consistency import Consistency, ConsistencyOrStr
from ..models.enums.min_grade import MinGradeOrStr
from ..models.enums.side_list_positions import SideListPositionsOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Positions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PositionsWithRawResponse(client, server, auth)

    def list_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        consistency: ConsistencyOrStr | None = Consistency.LIVE,
        min_size: float | None = 100.0,
        category: str | None = None,
        condition_id: str | None = None,
        wallet: list[str] | None = None,
        wallet_query: list[str] | None = None,
        min_grade: MinGradeOrStr | None = None,
        side: SideListPositionsOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1PositionsResponse:
        """Returns the current positions-board feed backed by the wallet_positions mirror. Ordered by current_value_usd
        DESC with deterministic (wallet, condition_id, outcome_index) tiebreakers. Pre-reconcile rows (current_value_usd
        IS NULL) are excluded. Positions on resolved markets are excluded: a position leaves the feed when its market
        resolves, so a condition_id read of a resolved market returns no rows. Positions on markets outside sports and
        esports are excluded on every read, the board and wallet reads included. Cursor-paginated. Every filter pushes
        into SQL. Deep cursor pages cost the same as the first page: the value bounds and the cursor are index
        conditions, so a page never rescans the feed from the top. With wallet, the same feed is read for one wallet or
        a book of up to 25 wallets from each wallet's own ordered index range, so the pages are that wallet's complete
        reconciled binary open positions on sports and esports markets and the cost is the page, never the board.
        min_size defaults to 100 on the board read, so a request with no wallet and no min_size drops positions valued
        under 100 USD; with wallet it defaults to 0 instead. Send min_size=0 to include every reconciled position. What
        a wallet read does not return: positions with shares at 0 (closed), positions on resolved markets (redeemable or
        already redeemed), positions on markets outside sports and esports, rows the reconciler has not valued yet
        (current_value_usd IS NULL), and non-binary outcomes; per-row last_reconciled_at and freshness say how old each
        valuation is. Each row also carries additive ``exact`` source atoms as decimal strings with unit, scale and
        basis metadata; parse those values with decimal-safe arithmetic and do not reconstruct them from the
        display-safe numeric fields. The response adds a top-level ``data_quality`` object beside ``data``, with
        positions, trader, and market groups owned by ``wallet_positions.last_reconciled_at|updated_at``,
        ``traders.last_synced``, and ``market_canonical.last_refreshed_at``. Its stored clocks are part of the ETag;
        ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of current positions to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            consistency: live (default) reads the current value-ordered board. snapshot requires wallet and freezes up
                to 500 matching rows and 2 MB for up to five minutes. Keep consistency=snapshot and the same effective
                filters on every page; changing filters returns 400. A new first page from the same API key replaces its
                prior snapshot; replacement or expiry returns cursor_expired.
            min_size: Minimum current position value in USD. Defaults to 100 when omitted, or to 0 when wallet is
                present; send 0 to include every reconciled position.
            category: Exact match against provider-backed market_canonical.category. Sports and esports only (#27311): a
                category outside them returns 400 bad_request with param category and names the accepted buckets.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                emitted by V1 responses. Combine with min_size=0 for every reconciled position in that market; an
                unknown id or a resolved market returns []. A market outside sports and esports returns 404 not_found
                with error.reason=market_out_of_scope (#27311). Without condition_id the board and wallet reads list
                sports and esports markets only.
            wallet: Scope to one wallet or a book of wallets (repeatable, up to 25 per request; comma-separated values
                inside one occurrence also work). Each value is a wallet address, a known username, or a trd_-prefixed
                trader id, resolved like /api/v1/trader/{address}. The response keeps the board's order and cursor, so
                pages of a book interleave wallets by current_value_usd. An address this API has never tracked returns
                its mirror rows or an empty list; a username or trader id that resolves to nothing is a 404 naming
                wallet; more than 25 values is a 400. min_size defaults to 0 when wallet is present.
            wallet_query: Backward-compatible bracket alias for wallet. Repeatable; same values and limits.
            min_grade: Minimum trader grade allowlist. ``A`` matches S and A; ``B`` matches S, A, B; etc.
            side: Filter by the binary outcome side. ``yes`` maps to outcome_index=0, ``no`` to outcome_index=1.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of positions

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied A wallet value that
                resolves to no trader: a username or trd_-prefixed trader ID with no match. error.param is wallet. An
                address 0xinsider does not track is not an error; it returns the rows stored for it, or an empty list.
                error.reason="market_out_of_scope" (#27311): condition_id names a market outside sports and esports,
                which 0xinsider serves exclusively; stop requesting it. Both carry error.code="not_found". The handler
                did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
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
            self._with_raw_response.list_positions(
                limit=limit,
                cursor=cursor,
                consistency=consistency,
                min_size=min_size,
                category=category,
                condition_id=condition_id,
                wallet=wallet,
                wallet_query=wallet_query,
                min_grade=min_grade,
                side=side,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PositionsWithRawResponse:
        return self._with_raw_response


class AsyncPositions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPositionsWithRawResponse(client, server, auth)

    async def list_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        consistency: ConsistencyOrStr | None = Consistency.LIVE,
        min_size: float | None = 100.0,
        category: str | None = None,
        condition_id: str | None = None,
        wallet: list[str] | None = None,
        wallet_query: list[str] | None = None,
        min_grade: MinGradeOrStr | None = None,
        side: SideListPositionsOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1PositionsResponse:
        """Returns the current positions-board feed backed by the wallet_positions mirror. Ordered by current_value_usd
        DESC with deterministic (wallet, condition_id, outcome_index) tiebreakers. Pre-reconcile rows (current_value_usd
        IS NULL) are excluded. Positions on resolved markets are excluded: a position leaves the feed when its market
        resolves, so a condition_id read of a resolved market returns no rows. Positions on markets outside sports and
        esports are excluded on every read, the board and wallet reads included. Cursor-paginated. Every filter pushes
        into SQL. Deep cursor pages cost the same as the first page: the value bounds and the cursor are index
        conditions, so a page never rescans the feed from the top. With wallet, the same feed is read for one wallet or
        a book of up to 25 wallets from each wallet's own ordered index range, so the pages are that wallet's complete
        reconciled binary open positions on sports and esports markets and the cost is the page, never the board.
        min_size defaults to 100 on the board read, so a request with no wallet and no min_size drops positions valued
        under 100 USD; with wallet it defaults to 0 instead. Send min_size=0 to include every reconciled position. What
        a wallet read does not return: positions with shares at 0 (closed), positions on resolved markets (redeemable or
        already redeemed), positions on markets outside sports and esports, rows the reconciler has not valued yet
        (current_value_usd IS NULL), and non-binary outcomes; per-row last_reconciled_at and freshness say how old each
        valuation is. Each row also carries additive ``exact`` source atoms as decimal strings with unit, scale and
        basis metadata; parse those values with decimal-safe arithmetic and do not reconstruct them from the
        display-safe numeric fields. The response adds a top-level ``data_quality`` object beside ``data``, with
        positions, trader, and market groups owned by ``wallet_positions.last_reconciled_at|updated_at``,
        ``traders.last_synced``, and ``market_canonical.last_refreshed_at``. Its stored clocks are part of the ETag;
        ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of current positions to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            consistency: live (default) reads the current value-ordered board. snapshot requires wallet and freezes up
                to 500 matching rows and 2 MB for up to five minutes. Keep consistency=snapshot and the same effective
                filters on every page; changing filters returns 400. A new first page from the same API key replaces its
                prior snapshot; replacement or expiry returns cursor_expired.
            min_size: Minimum current position value in USD. Defaults to 100 when omitted, or to 0 when wallet is
                present; send 0 to include every reconciled position.
            category: Exact match against provider-backed market_canonical.category. Sports and esports only (#27311): a
                category outside them returns 400 bad_request with param category and names the accepted buckets.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                emitted by V1 responses. Combine with min_size=0 for every reconciled position in that market; an
                unknown id or a resolved market returns []. A market outside sports and esports returns 404 not_found
                with error.reason=market_out_of_scope (#27311). Without condition_id the board and wallet reads list
                sports and esports markets only.
            wallet: Scope to one wallet or a book of wallets (repeatable, up to 25 per request; comma-separated values
                inside one occurrence also work). Each value is a wallet address, a known username, or a trd_-prefixed
                trader id, resolved like /api/v1/trader/{address}. The response keeps the board's order and cursor, so
                pages of a book interleave wallets by current_value_usd. An address this API has never tracked returns
                its mirror rows or an empty list; a username or trader id that resolves to nothing is a 404 naming
                wallet; more than 25 values is a 400. min_size defaults to 0 when wallet is present.
            wallet_query: Backward-compatible bracket alias for wallet. Repeatable; same values and limits.
            min_grade: Minimum trader grade allowlist. ``A`` matches S and A; ``B`` matches S, A, B; etc.
            side: Filter by the binary outcome side. ``yes`` maps to outcome_index=0, ``no`` to outcome_index=1.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Page of positions

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied A wallet value that
                resolves to no trader: a username or trd_-prefixed trader ID with no match. error.param is wallet. An
                address 0xinsider does not track is not an error; it returns the rows stored for it, or an empty list.
                error.reason="market_out_of_scope" (#27311): condition_id names a market outside sports and esports,
                which 0xinsider serves exclusively; stop requesting it. Both carry error.code="not_found". The handler
                did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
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
            await self._with_raw_response.list_positions(
                limit=limit,
                cursor=cursor,
                consistency=consistency,
                min_size=min_size,
                category=category,
                condition_id=condition_id,
                wallet=wallet,
                wallet_query=wallet_query,
                min_grade=min_grade,
                side=side,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPositionsWithRawResponse:
        return self._with_raw_response


class PositionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        consistency: ConsistencyOrStr | None = Consistency.LIVE,
        min_size: float | None = 100.0,
        category: str | None = None,
        condition_id: str | None = None,
        wallet: list[str] | None = None,
        wallet_query: list[str] | None = None,
        min_grade: MinGradeOrStr | None = None,
        side: SideListPositionsOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PositionsResponse, ListPositionsErrorBody]:
        """Returns the current positions-board feed backed by the wallet_positions mirror. Ordered by current_value_usd
        DESC with deterministic (wallet, condition_id, outcome_index) tiebreakers. Pre-reconcile rows (current_value_usd
        IS NULL) are excluded. Positions on resolved markets are excluded: a position leaves the feed when its market
        resolves, so a condition_id read of a resolved market returns no rows. Positions on markets outside sports and
        esports are excluded on every read, the board and wallet reads included. Cursor-paginated. Every filter pushes
        into SQL. Deep cursor pages cost the same as the first page: the value bounds and the cursor are index
        conditions, so a page never rescans the feed from the top. With wallet, the same feed is read for one wallet or
        a book of up to 25 wallets from each wallet's own ordered index range, so the pages are that wallet's complete
        reconciled binary open positions on sports and esports markets and the cost is the page, never the board.
        min_size defaults to 100 on the board read, so a request with no wallet and no min_size drops positions valued
        under 100 USD; with wallet it defaults to 0 instead. Send min_size=0 to include every reconciled position. What
        a wallet read does not return: positions with shares at 0 (closed), positions on resolved markets (redeemable or
        already redeemed), positions on markets outside sports and esports, rows the reconciler has not valued yet
        (current_value_usd IS NULL), and non-binary outcomes; per-row last_reconciled_at and freshness say how old each
        valuation is. Each row also carries additive ``exact`` source atoms as decimal strings with unit, scale and
        basis metadata; parse those values with decimal-safe arithmetic and do not reconstruct them from the
        display-safe numeric fields. The response adds a top-level ``data_quality`` object beside ``data``, with
        positions, trader, and market groups owned by ``wallet_positions.last_reconciled_at|updated_at``,
        ``traders.last_synced``, and ``market_canonical.last_refreshed_at``. Its stored clocks are part of the ETag;
        ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of current positions to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            consistency: live (default) reads the current value-ordered board. snapshot requires wallet and freezes up
                to 500 matching rows and 2 MB for up to five minutes. Keep consistency=snapshot and the same effective
                filters on every page; changing filters returns 400. A new first page from the same API key replaces its
                prior snapshot; replacement or expiry returns cursor_expired.
            min_size: Minimum current position value in USD. Defaults to 100 when omitted, or to 0 when wallet is
                present; send 0 to include every reconciled position.
            category: Exact match against provider-backed market_canonical.category. Sports and esports only (#27311): a
                category outside them returns 400 bad_request with param category and names the accepted buckets.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                emitted by V1 responses. Combine with min_size=0 for every reconciled position in that market; an
                unknown id or a resolved market returns []. A market outside sports and esports returns 404 not_found
                with error.reason=market_out_of_scope (#27311). Without condition_id the board and wallet reads list
                sports and esports markets only.
            wallet: Scope to one wallet or a book of wallets (repeatable, up to 25 per request; comma-separated values
                inside one occurrence also work). Each value is a wallet address, a known username, or a trd_-prefixed
                trader id, resolved like /api/v1/trader/{address}. The response keeps the board's order and cursor, so
                pages of a book interleave wallets by current_value_usd. An address this API has never tracked returns
                its mirror rows or an empty list; a username or trader id that resolves to nothing is a 404 naming
                wallet; more than 25 values is a 400. min_size defaults to 0 when wallet is present.
            wallet_query: Backward-compatible bracket alias for wallet. Repeatable; same values and limits.
            min_grade: Minimum trader grade allowlist. ``A`` matches S and A; ``B`` matches S, A, B; etc.
            side: Filter by the binary outcome side. ``yes`` maps to outcome_index=0, ``no`` to outcome_index=1.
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
            url_template=self._server.default("/api/v1/positions"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[ConsistencyOrStr | None]("consistency", consistency),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[str | None]("condition_id", condition_id),
                param[list[str] | None]("wallet", wallet),
                param[list[str] | None]("wallet[]", wallet_query),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[SideListPositionsOrStr | None]("side", side),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1PositionsResponse],
            error_mapper=list_positions_error_mapper,
            request_options=request_options,
        )


class AsyncPositionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_positions(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        consistency: ConsistencyOrStr | None = Consistency.LIVE,
        min_size: float | None = 100.0,
        category: str | None = None,
        condition_id: str | None = None,
        wallet: list[str] | None = None,
        wallet_query: list[str] | None = None,
        min_grade: MinGradeOrStr | None = None,
        side: SideListPositionsOrStr | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PositionsResponse, ListPositionsErrorBody]:
        """Returns the current positions-board feed backed by the wallet_positions mirror. Ordered by current_value_usd
        DESC with deterministic (wallet, condition_id, outcome_index) tiebreakers. Pre-reconcile rows (current_value_usd
        IS NULL) are excluded. Positions on resolved markets are excluded: a position leaves the feed when its market
        resolves, so a condition_id read of a resolved market returns no rows. Positions on markets outside sports and
        esports are excluded on every read, the board and wallet reads included. Cursor-paginated. Every filter pushes
        into SQL. Deep cursor pages cost the same as the first page: the value bounds and the cursor are index
        conditions, so a page never rescans the feed from the top. With wallet, the same feed is read for one wallet or
        a book of up to 25 wallets from each wallet's own ordered index range, so the pages are that wallet's complete
        reconciled binary open positions on sports and esports markets and the cost is the page, never the board.
        min_size defaults to 100 on the board read, so a request with no wallet and no min_size drops positions valued
        under 100 USD; with wallet it defaults to 0 instead. Send min_size=0 to include every reconciled position. What
        a wallet read does not return: positions with shares at 0 (closed), positions on resolved markets (redeemable or
        already redeemed), positions on markets outside sports and esports, rows the reconciler has not valued yet
        (current_value_usd IS NULL), and non-binary outcomes; per-row last_reconciled_at and freshness say how old each
        valuation is. Each row also carries additive ``exact`` source atoms as decimal strings with unit, scale and
        basis metadata; parse those values with decimal-safe arithmetic and do not reconstruct them from the
        display-safe numeric fields. The response adds a top-level ``data_quality`` object beside ``data``, with
        positions, trader, and market groups owned by ``wallet_positions.last_reconciled_at|updated_at``,
        ``traders.last_synced``, and ``market_canonical.last_refreshed_at``. Its stored clocks are part of the ETag;
        ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of current positions to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            consistency: live (default) reads the current value-ordered board. snapshot requires wallet and freezes up
                to 500 matching rows and 2 MB for up to five minutes. Keep consistency=snapshot and the same effective
                filters on every page; changing filters returns 400. A new first page from the same API key replaces its
                prior snapshot; replacement or expiry returns cursor_expired.
            min_size: Minimum current position value in USD. Defaults to 100 when omitted, or to 0 when wallet is
                present; send 0 to include every reconciled position.
            category: Exact match against provider-backed market_canonical.category. Sports and esports only (#27311): a
                category outside them returns 400 bad_request with param category and names the accepted buckets.
            condition_id: Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id
                emitted by V1 responses. Combine with min_size=0 for every reconciled position in that market; an
                unknown id or a resolved market returns []. A market outside sports and esports returns 404 not_found
                with error.reason=market_out_of_scope (#27311). Without condition_id the board and wallet reads list
                sports and esports markets only.
            wallet: Scope to one wallet or a book of wallets (repeatable, up to 25 per request; comma-separated values
                inside one occurrence also work). Each value is a wallet address, a known username, or a trd_-prefixed
                trader id, resolved like /api/v1/trader/{address}. The response keeps the board's order and cursor, so
                pages of a book interleave wallets by current_value_usd. An address this API has never tracked returns
                its mirror rows or an empty list; a username or trader id that resolves to nothing is a 404 naming
                wallet; more than 25 values is a 400. min_size defaults to 0 when wallet is present.
            wallet_query: Backward-compatible bracket alias for wallet. Repeatable; same values and limits.
            min_grade: Minimum trader grade allowlist. ``A`` matches S and A; ``B`` matches S, A, B; etc.
            side: Filter by the binary outcome side. ``yes`` maps to outcome_index=0, ``no`` to outcome_index=1.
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
            url_template=self._server.default("/api/v1/positions"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[ConsistencyOrStr | None]("consistency", consistency),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[str | None]("condition_id", condition_id),
                param[list[str] | None]("wallet", wallet),
                param[list[str] | None]("wallet[]", wallet_query),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[SideListPositionsOrStr | None]("side", side),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1PositionsResponse],
            error_mapper=list_positions_error_mapper,
            request_options=request_options,
        )
