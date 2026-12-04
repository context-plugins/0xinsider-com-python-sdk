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
from ..errors.get_combo_error import GetComboErrorBody, get_combo_error_mapper
from ..errors.get_combos_summary_error import GetCombosSummaryErrorBody, get_combos_summary_error_mapper
from ..errors.list_combo_fills_error import ListComboFillsErrorBody, list_combo_fills_error_mapper
from ..models.combo_fills_response import ComboFillsResponse
from ..models.combo_response import ComboResponse
from ..models.combos_summary_response import CombosSummaryResponse
from ..models.enums.sort import Sort, SortOrStr
from ..models.enums.window import WindowOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Combos:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CombosWithRawResponse(client, server, auth)

    def get_combo(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ComboResponse:
        """Returns one Polymarket combo with its legs, conjunction result, all-time trade totals, newest 100 taker
        fills, lifecycle totals, and ingest coverage. Requires an active Pro or Max API key. Detail retains execution
        history above the listing price cap. A malformed combo ID returns 400; an unknown well-formed ID returns 404. A
        combo with a leg outside sports and esports returns 404 not_found with error.reason=market_out_of_scope
        (#27449). Null lifecycle or missing leg facts remain unknown.

        Args:
            condition_id: Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary
                market condition ID.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get combo detail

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
                meta.request_id equal to X-Request-Id. Unexpected server error Combo reads may be temporarily
                unavailable (code internal_error). A verified database outage uses code rate_limit_unavailable with
                reason database_unavailable. Middleware may also refuse rate-limit admission with code
                rate_limit_unavailable. Retry a transient read after a short delay; honor Retry-After when present. Not
                found. error.reason="market_out_of_scope" (#27449): the combo is real but has a leg on a market outside
                product scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting
                this combo. Without error.reason, no indexed combo preparation or fill exists for this well-formed
                condition_id. Both carry error.code="not_found". ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_combo(
                condition_id,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_combos_summary(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CombosSummaryResponse:
        """Returns the stored count of traded combos whose YES conjunction remains pending, with its computation
        timestamp. Sports and esports only (#27449): a combo with a leg outside them is not counted. Requires an active
        Pro or Max API key. The count is refreshed by the ingest owner at most every five minutes and cached for 60
        seconds. A null live value is unknown, never zero.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get live combo count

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
                meta.request_id equal to X-Request-Id. Unexpected server error Combo reads may be temporarily
                unavailable (code internal_error). A verified database outage uses code rate_limit_unavailable with
                reason database_unavailable. Middleware may also refuse rate-limit admission with code
                rate_limit_unavailable. Retry a transient read after a short delay; honor Retry-After when present.
                ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_combos_summary(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def list_combo_fills(
        self,
        *,
        result: str | None = None,
        legs: str | None = None,
        min_stake: int | None = 0,
        min_multiplier: int | None = 0,
        grades: str | None = None,
        sports: str | None = None,
        sort: SortOrStr | None = Sort.RECENT,
        window: WindowOrStr | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        offset: int | None = 0,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ComboFillsResponse:
        """Returns live Polymarket combo taker fills with exact decimal-string economics, wallet identities, grades,
        legs, conjunction results, and ingest coverage. Requires an active Pro or Max API key. Listing includes
        executions with price at most 0.95; use combo detail for complete history. Sports and esports only (#27449): a
        fill is listed only when every leg of its combo is a sports or esports market; a combo with a leg on any other
        market never appears, and filters, page sizes and continuations apply after that exclusion. Recent ordering uses
        an exclusive cursor; largest and payout use offsets. Continuations are based on page fullness and may lead to an
        empty final page.

        Args:
            result: CSV of pending, won, or lost; all clears the filter. Unknown results appear only in unfiltered
                lists.
            legs: CSV of 2, 3, 4, or 5+; all clears the filter. A combo matches any named pick count.
            min_stake: Minimum collateral in whole USDC.
            min_multiplier: 0 disables the filter; otherwise use 2..1000000. Minimum shares per dollar at execution.
            grades: CSV of S, A, B, C, D, F; all clears the filter. Ungraded wallets do not match.
            sports: CSV of nfl, ncaaf, nba, wnba, baseball, hockey, soccer, tennis, table-tennis, esports, mma, boxing,
                golf, cricket, f1, pickleball; all clears the filter. Matches when any leg belongs to a selected sport.
            sort: Recent is newest first; largest ranks collateral; payout ranks buy-fill shares and excludes sells.
            window: Defaults to all for recent and 24h for largest or payout.
            limit: Page size. Integer values outside the range are clamped to 1..200.
            cursor: Exclusive block_number:log_index cursor for recent only; send the returned next_cursor unchanged.
            offset: Offset for ranked largest or payout ordering; use returned next_offset.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List combo fills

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
                meta.request_id equal to X-Request-Id. Unexpected server error Combo reads may be temporarily
                unavailable (code internal_error). A verified database outage uses code rate_limit_unavailable with
                reason database_unavailable. Middleware may also refuse rate-limit admission with code
                rate_limit_unavailable. Retry a transient read after a short delay; honor Retry-After when present. A
                sport filter whose index is still being built uses reason read_model_warming, with Retry-After and
                error.retry_at. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_combo_fills(
                result=result,
                legs=legs,
                min_stake=min_stake,
                min_multiplier=min_multiplier,
                grades=grades,
                sports=sports,
                sort=sort,
                window=window,
                limit=limit,
                cursor=cursor,
                offset=offset,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CombosWithRawResponse:
        return self._with_raw_response


class AsyncCombos:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCombosWithRawResponse(client, server, auth)

    async def get_combo(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ComboResponse:
        """Returns one Polymarket combo with its legs, conjunction result, all-time trade totals, newest 100 taker
        fills, lifecycle totals, and ingest coverage. Requires an active Pro or Max API key. Detail retains execution
        history above the listing price cap. A malformed combo ID returns 400; an unknown well-formed ID returns 404. A
        combo with a leg outside sports and esports returns 404 not_found with error.reason=market_out_of_scope
        (#27449). Null lifecycle or missing leg facts remain unknown.

        Args:
            condition_id: Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary
                market condition ID.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get combo detail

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
                meta.request_id equal to X-Request-Id. Unexpected server error Combo reads may be temporarily
                unavailable (code internal_error). A verified database outage uses code rate_limit_unavailable with
                reason database_unavailable. Middleware may also refuse rate-limit admission with code
                rate_limit_unavailable. Retry a transient read after a short delay; honor Retry-After when present. Not
                found. error.reason="market_out_of_scope" (#27449): the combo is real but has a leg on a market outside
                product scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting
                this combo. Without error.reason, no indexed combo preparation or fill exists for this well-formed
                condition_id. Both carry error.code="not_found". ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_combo(
                condition_id,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_combos_summary(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CombosSummaryResponse:
        """Returns the stored count of traded combos whose YES conjunction remains pending, with its computation
        timestamp. Sports and esports only (#27449): a combo with a leg outside them is not counted. Requires an active
        Pro or Max API key. The count is refreshed by the ingest owner at most every five minutes and cached for 60
        seconds. A null live value is unknown, never zero.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get live combo count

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
                meta.request_id equal to X-Request-Id. Unexpected server error Combo reads may be temporarily
                unavailable (code internal_error). A verified database outage uses code rate_limit_unavailable with
                reason database_unavailable. Middleware may also refuse rate-limit admission with code
                rate_limit_unavailable. Retry a transient read after a short delay; honor Retry-After when present.
                ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_combos_summary(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def list_combo_fills(
        self,
        *,
        result: str | None = None,
        legs: str | None = None,
        min_stake: int | None = 0,
        min_multiplier: int | None = 0,
        grades: str | None = None,
        sports: str | None = None,
        sort: SortOrStr | None = Sort.RECENT,
        window: WindowOrStr | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        offset: int | None = 0,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ComboFillsResponse:
        """Returns live Polymarket combo taker fills with exact decimal-string economics, wallet identities, grades,
        legs, conjunction results, and ingest coverage. Requires an active Pro or Max API key. Listing includes
        executions with price at most 0.95; use combo detail for complete history. Sports and esports only (#27449): a
        fill is listed only when every leg of its combo is a sports or esports market; a combo with a leg on any other
        market never appears, and filters, page sizes and continuations apply after that exclusion. Recent ordering uses
        an exclusive cursor; largest and payout use offsets. Continuations are based on page fullness and may lead to an
        empty final page.

        Args:
            result: CSV of pending, won, or lost; all clears the filter. Unknown results appear only in unfiltered
                lists.
            legs: CSV of 2, 3, 4, or 5+; all clears the filter. A combo matches any named pick count.
            min_stake: Minimum collateral in whole USDC.
            min_multiplier: 0 disables the filter; otherwise use 2..1000000. Minimum shares per dollar at execution.
            grades: CSV of S, A, B, C, D, F; all clears the filter. Ungraded wallets do not match.
            sports: CSV of nfl, ncaaf, nba, wnba, baseball, hockey, soccer, tennis, table-tennis, esports, mma, boxing,
                golf, cricket, f1, pickleball; all clears the filter. Matches when any leg belongs to a selected sport.
            sort: Recent is newest first; largest ranks collateral; payout ranks buy-fill shares and excludes sells.
            window: Defaults to all for recent and 24h for largest or payout.
            limit: Page size. Integer values outside the range are clamped to 1..200.
            cursor: Exclusive block_number:log_index cursor for recent only; send the returned next_cursor unchanged.
            offset: Offset for ranked largest or payout ordering; use returned next_offset.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List combo fills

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
                meta.request_id equal to X-Request-Id. Unexpected server error Combo reads may be temporarily
                unavailable (code internal_error). A verified database outage uses code rate_limit_unavailable with
                reason database_unavailable. Middleware may also refuse rate-limit admission with code
                rate_limit_unavailable. Retry a transient read after a short delay; honor Retry-After when present. A
                sport filter whose index is still being built uses reason read_model_warming, with Retry-After and
                error.retry_at. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_combo_fills(
                result=result,
                legs=legs,
                min_stake=min_stake,
                min_multiplier=min_multiplier,
                grades=grades,
                sports=sports,
                sort=sort,
                window=window,
                limit=limit,
                cursor=cursor,
                offset=offset,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCombosWithRawResponse:
        return self._with_raw_response


class CombosWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_combo(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ComboResponse, GetComboErrorBody]:
        """Returns one Polymarket combo with its legs, conjunction result, all-time trade totals, newest 100 taker
        fills, lifecycle totals, and ingest coverage. Requires an active Pro or Max API key. Detail retains execution
        history above the listing price cap. A malformed combo ID returns 400; an unknown well-formed ID returns 404. A
        combo with a leg outside sports and esports returns 404 not_found with error.reason=market_out_of_scope
        (#27449). Null lifecycle or missing leg facts remain unknown.

        Args:
            condition_id: Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary
                market condition ID.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/combos/{condition_id}"),
            path_params=[param[str]("condition_id", condition_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ComboResponse],
            error_mapper=get_combo_error_mapper,
            request_options=request_options,
        )

    def get_combos_summary(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CombosSummaryResponse, GetCombosSummaryErrorBody]:
        """Returns the stored count of traded combos whose YES conjunction remains pending, with its computation
        timestamp. Sports and esports only (#27449): a combo with a leg outside them is not counted. Requires an active
        Pro or Max API key. The count is refreshed by the ingest owner at most every five minutes and cached for 60
        seconds. A null live value is unknown, never zero.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/combos/summary"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[CombosSummaryResponse],
            error_mapper=get_combos_summary_error_mapper,
            request_options=request_options,
        )

    def list_combo_fills(
        self,
        *,
        result: str | None = None,
        legs: str | None = None,
        min_stake: int | None = 0,
        min_multiplier: int | None = 0,
        grades: str | None = None,
        sports: str | None = None,
        sort: SortOrStr | None = Sort.RECENT,
        window: WindowOrStr | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        offset: int | None = 0,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ComboFillsResponse, ListComboFillsErrorBody]:
        """Returns live Polymarket combo taker fills with exact decimal-string economics, wallet identities, grades,
        legs, conjunction results, and ingest coverage. Requires an active Pro or Max API key. Listing includes
        executions with price at most 0.95; use combo detail for complete history. Sports and esports only (#27449): a
        fill is listed only when every leg of its combo is a sports or esports market; a combo with a leg on any other
        market never appears, and filters, page sizes and continuations apply after that exclusion. Recent ordering uses
        an exclusive cursor; largest and payout use offsets. Continuations are based on page fullness and may lead to an
        empty final page.

        Args:
            result: CSV of pending, won, or lost; all clears the filter. Unknown results appear only in unfiltered
                lists.
            legs: CSV of 2, 3, 4, or 5+; all clears the filter. A combo matches any named pick count.
            min_stake: Minimum collateral in whole USDC.
            min_multiplier: 0 disables the filter; otherwise use 2..1000000. Minimum shares per dollar at execution.
            grades: CSV of S, A, B, C, D, F; all clears the filter. Ungraded wallets do not match.
            sports: CSV of nfl, ncaaf, nba, wnba, baseball, hockey, soccer, tennis, table-tennis, esports, mma, boxing,
                golf, cricket, f1, pickleball; all clears the filter. Matches when any leg belongs to a selected sport.
            sort: Recent is newest first; largest ranks collateral; payout ranks buy-fill shares and excludes sells.
            window: Defaults to all for recent and 24h for largest or payout.
            limit: Page size. Integer values outside the range are clamped to 1..200.
            cursor: Exclusive block_number:log_index cursor for recent only; send the returned next_cursor unchanged.
            offset: Offset for ranked largest or payout ordering; use returned next_offset.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/combos/fills"),
            query_params=[
                param[str | None]("result", result),
                param[str | None]("legs", legs),
                param[int | None]("min_stake", min_stake),
                param[int | None]("min_multiplier", min_multiplier),
                param[str | None]("grades", grades),
                param[str | None]("sports", sports),
                param[SortOrStr | None]("sort", sort),
                param[WindowOrStr | None]("window", window),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[int | None]("offset", offset),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ComboFillsResponse],
            error_mapper=list_combo_fills_error_mapper,
            request_options=request_options,
        )


class AsyncCombosWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_combo(
        self,
        condition_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ComboResponse, GetComboErrorBody]:
        """Returns one Polymarket combo with its legs, conjunction result, all-time trade totals, newest 100 taker
        fills, lifecycle totals, and ingest coverage. Requires an active Pro or Max API key. Detail retains execution
        history above the listing price cap. A malformed combo ID returns 400; an unknown well-formed ID returns 404. A
        combo with a leg outside sports and esports returns 404 not_found with error.reason=market_out_of_scope
        (#27449). Null lifecycle or missing leg facts remain unknown.

        Args:
            condition_id: Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary
                market condition ID.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/combos/{condition_id}"),
            path_params=[param[str]("condition_id", condition_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ComboResponse],
            error_mapper=get_combo_error_mapper,
            request_options=request_options,
        )

    async def get_combos_summary(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CombosSummaryResponse, GetCombosSummaryErrorBody]:
        """Returns the stored count of traded combos whose YES conjunction remains pending, with its computation
        timestamp. Sports and esports only (#27449): a combo with a leg outside them is not counted. Requires an active
        Pro or Max API key. The count is refreshed by the ingest owner at most every five minutes and cached for 60
        seconds. A null live value is unknown, never zero.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/combos/summary"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[CombosSummaryResponse],
            error_mapper=get_combos_summary_error_mapper,
            request_options=request_options,
        )

    async def list_combo_fills(
        self,
        *,
        result: str | None = None,
        legs: str | None = None,
        min_stake: int | None = 0,
        min_multiplier: int | None = 0,
        grades: str | None = None,
        sports: str | None = None,
        sort: SortOrStr | None = Sort.RECENT,
        window: WindowOrStr | None = None,
        limit: int | None = 50,
        cursor: str | None = None,
        offset: int | None = 0,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ComboFillsResponse, ListComboFillsErrorBody]:
        """Returns live Polymarket combo taker fills with exact decimal-string economics, wallet identities, grades,
        legs, conjunction results, and ingest coverage. Requires an active Pro or Max API key. Listing includes
        executions with price at most 0.95; use combo detail for complete history. Sports and esports only (#27449): a
        fill is listed only when every leg of its combo is a sports or esports market; a combo with a leg on any other
        market never appears, and filters, page sizes and continuations apply after that exclusion. Recent ordering uses
        an exclusive cursor; largest and payout use offsets. Continuations are based on page fullness and may lead to an
        empty final page.

        Args:
            result: CSV of pending, won, or lost; all clears the filter. Unknown results appear only in unfiltered
                lists.
            legs: CSV of 2, 3, 4, or 5+; all clears the filter. A combo matches any named pick count.
            min_stake: Minimum collateral in whole USDC.
            min_multiplier: 0 disables the filter; otherwise use 2..1000000. Minimum shares per dollar at execution.
            grades: CSV of S, A, B, C, D, F; all clears the filter. Ungraded wallets do not match.
            sports: CSV of nfl, ncaaf, nba, wnba, baseball, hockey, soccer, tennis, table-tennis, esports, mma, boxing,
                golf, cricket, f1, pickleball; all clears the filter. Matches when any leg belongs to a selected sport.
            sort: Recent is newest first; largest ranks collateral; payout ranks buy-fill shares and excludes sells.
            window: Defaults to all for recent and 24h for largest or payout.
            limit: Page size. Integer values outside the range are clamped to 1..200.
            cursor: Exclusive block_number:log_index cursor for recent only; send the returned next_cursor unchanged.
            offset: Offset for ranked largest or payout ordering; use returned next_offset.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: ETag from a prior response; a matching representation returns 304.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/combos/fills"),
            query_params=[
                param[str | None]("result", result),
                param[str | None]("legs", legs),
                param[int | None]("min_stake", min_stake),
                param[int | None]("min_multiplier", min_multiplier),
                param[str | None]("grades", grades),
                param[str | None]("sports", sports),
                param[SortOrStr | None]("sort", sort),
                param[WindowOrStr | None]("window", window),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[int | None]("offset", offset),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ComboFillsResponse],
            error_mapper=list_combo_fills_error_mapper,
            request_options=request_options,
        )
