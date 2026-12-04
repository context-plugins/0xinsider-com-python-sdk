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
from ..errors.get_large_trade_error import GetLargeTradeErrorBody, get_large_trade_error_mapper
from ..errors.get_whale_trade_error import GetWhaleTradeErrorBody, get_whale_trade_error_mapper
from ..errors.list_large_trade_counterparty_executions_error import (
    ListLargeTradeCounterpartyExecutionsErrorBody,
    list_large_trade_counterparty_executions_error_mapper,
)
from ..errors.list_large_trade_counterparty_makers_error import (
    ListLargeTradeCounterpartyMakersErrorBody,
    list_large_trade_counterparty_makers_error_mapper,
)
from ..errors.list_large_trade_history_error import (
    ListLargeTradeHistoryErrorBody,
    list_large_trade_history_error_mapper,
)
from ..errors.list_large_trades_error import ListLargeTradesErrorBody, list_large_trades_error_mapper
from ..errors.list_whale_trade_counterparty_executions_error import (
    ListWhaleTradeCounterpartyExecutionsErrorBody,
    list_whale_trade_counterparty_executions_error_mapper,
)
from ..errors.list_whale_trade_counterparty_makers_error import (
    ListWhaleTradeCounterpartyMakersErrorBody,
    list_whale_trade_counterparty_makers_error_mapper,
)
from ..errors.list_whale_trade_history_error import (
    ListWhaleTradeHistoryErrorBody,
    list_whale_trade_history_error_mapper,
)
from ..errors.list_whale_trades_error import ListWhaleTradesErrorBody, list_whale_trades_error_mapper
from ..models.api_v1_large_trades_counterparties_executions_makers_response import (
    ApiV1LargeTradesCounterpartiesExecutionsMakersResponse,
)
from ..models.api_v1_large_trades_counterparties_executions_response import (
    ApiV1LargeTradesCounterpartiesExecutionsResponse,
)
from ..models.api_v1_large_trades_history_response import ApiV1LargeTradesHistoryResponse
from ..models.api_v1_large_trades_response import ApiV1LargeTradesResponse
from ..models.api_v1_large_trades_response_get_large_trade import ApiV1LargeTradesResponseGetLargeTrade
from ..models.api_v1_whale_trades_counterparties_executions_makers_response import (
    ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse,
)
from ..models.api_v1_whale_trades_counterparties_executions_response import (
    ApiV1WhaleTradesCounterpartiesExecutionsResponse,
)
from ..models.api_v1_whale_trades_history_response import ApiV1WhaleTradesHistoryResponse
from ..models.api_v1_whale_trades_response import ApiV1WhaleTradesResponse
from ..models.api_v1_whale_trades_response_get_whale_trade import ApiV1WhaleTradesResponseGetWhaleTrade
from ..models.enums.min_grade import MinGradeOrStr
from ..models.enums.platform import PlatformOrStr
from ..models.enums.sort0_xinsider_com_large_trades_api import (
    Sort0XinsiderComLargeTradesApi,
    Sort0XinsiderComLargeTradesApiOrStr,
)
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class LargeTrades:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LargeTradesWithRawResponse(client, server, auth)

    def get_large_trade(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesResponseGetLargeTrade:
        """Returns one large trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed large trade id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Large trade

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, no large trade with this id is visible to the V1 projection: none is stored, or a
                stored trade's trader or market enrichment has not synced yet, so a trade a list just returned can
                become visible on a later request (#27581). Both carry error.code="not_found". The handler did not
                answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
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
            self._with_raw_response.get_large_trade(
                id_, x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def get_whale_trade(
        self, id_: str, *, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1WhaleTradesResponseGetWhaleTrade:
        """Returns one whale trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.
        Deprecated alias of GET /api/v1/large-trades/{id}, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed whale trade id.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Whale trade

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, no large trade with this id is visible to the V1 projection: none is stored, or a
                stored trade's trader or market enrichment has not synced yet, so a trade a list just returned can
                become visible on a later request (#27581). Both carry error.code="not_found". The handler did not
                answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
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
            self._with_raw_response.get_whale_trade(id_, if_none_match=if_none_match, request_options=request_options)
        )

    def list_large_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesCounterpartiesExecutionsResponse:
        """Returns a bounded execution page from the immutable snapshot emitted by large-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty execution page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_large_trade_counterparty_executions(
                id_,
                snapshot_id,
                cursor=cursor,
                limit=limit,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    def list_large_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesCounterpartiesExecutionsMakersResponse:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty maker page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_large_trade_counterparty_makers(
                id_, execution_id, snapshot_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def list_large_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesHistoryResponse:
        """Returns historical large trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. POINT IN TIME: signal_score, trader.grade and the min_grade
        filter carry today's values on every row however old, so a backtest that selects by them selects wallets on what
        they did after the trade. The point-in-time fields are recorded_signal_score (from 2026-08-03T11:59Z; null
        before, and never backfilled, because the trader statistics it reads at insert were not kept for older rows) and
        trader.grade_at_trade with trader.grade_at_trade_status (from 2026-09-19T23:00Z; unknown before). CAPTURE RULES
        changed over the archive's life: rows before 2026-02-02 are sparse (at most a few hundred a month); from
        2026-02-02 the floor was 3,000 USD (1.4% of rows through 2026-07-05 are smaller) and trades at any price were
        kept; from 2026-07-06 a trade is kept at 10,000 USD or more (1,000 USD in earnings markets) and only when priced
        below 0.97 (0.99 in earnings markets). Pass min_size=10000 for one size rule across the whole range; monthly row
        counts still follow the sports calendar. Until 2026-07-17 one match could be stored twice, once per wallet: from
        2026-05-01 to 2026-07-17, 27.7% of rows at 10,000 USD or more share a transaction and market with another stored
        wallet, almost always a Yes buyer and a No buyer filled against each other. From 2026-07-18 a row is the taker's
        side only. Before 2026-05 the transaction hash is mostly absent, so the share cannot be measured there. From
        2026-09-23 a fill must ALSO be at least 0.1% of its market's recorded traded volume, Polymarket's own share
        count, so a $10,000 print that lands in a market which has already traded tens of millions of shares is no
        longer kept; rows written before that date were not re-filtered. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD. The capture floor was 3,000 USD before 2026-07-06 and 10,000 USD from
                then (1,000 USD in earnings markets), so 10000 gives one size rule across the whole archive. From
                2026-09-23 a fill must also be at least 0.1% of its market's recorded traded volume (Polymarket's own
                share count); rows written before that date were not re-filtered.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, username, or trd_-prefixed trader ID,
                resolved against the traders table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade), not at trade time. On a historical window it
                selects wallets by a grade they may have earned after the trade; for a point-in-time rule filter on
                trader.grade_at_trade instead. A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Historical large trade replay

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
            self._with_raw_response.list_large_trade_history(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                condition_id=condition_id,
                trader=trader,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                platform=platform,
                from_=from_,
                to=to,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_large_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesResponse:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. The response adds a top-level ``data_quality`` object beside ``data``, grouping alert, trade,
        trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid`` is reported
        as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the
        ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the answer holds only
        the trades recorded after the one you name, and with If-None-Match a poll that finds none is 304 with an empty
        body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of large trades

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
            self._with_raw_response.list_large_trades(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                since=since,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_whale_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesCounterpartiesExecutionsResponse:
        """Returns a bounded execution page from the immutable snapshot emitted by whale-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty execution page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_whale_trade_counterparty_executions(
                id_,
                snapshot_id,
                cursor=cursor,
                limit=limit,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    def list_whale_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers, kept live until its sunset on
        2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745,
        2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy
        (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the
        path answers 410 Gone with error.code endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty maker page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_whale_trade_counterparty_makers(
                id_, execution_id, snapshot_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def list_whale_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesHistoryResponse:
        """Returns historical whale trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. Deprecated alias of GET /api/v1/large-trades/history, kept
        live until its sunset on 2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC
        9745, 2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning
        policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after
        which the path answers 410 Gone with error.code endpoint_retired. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, or username resolved against the traders
                table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Historical whale trade replay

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
            self._with_raw_response.list_whale_trade_history(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                condition_id=condition_id,
                trader=trader,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                platform=platform,
                from_=from_,
                to=to,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def list_whale_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesResponse:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. Deprecated alias of GET /api/v1/large-trades, kept live until its sunset on 2027-02-01
        (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a
        ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``).
        ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with
        error.code endpoint_retired. The response adds a top-level ``data_quality`` object beside ``data``, grouping
        alert, trade, trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid``
        is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are
        part of the ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the
        answer holds only the trades recorded after the one you name, and with If-None-Match a poll that finds none is
        304 with an empty body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade). A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of whale trades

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
            self._with_raw_response.list_whale_trades(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                since=since,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LargeTradesWithRawResponse:
        return self._with_raw_response


class AsyncLargeTrades:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLargeTradesWithRawResponse(client, server, auth)

    async def get_large_trade(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesResponseGetLargeTrade:
        """Returns one large trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed large trade id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Large trade

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, no large trade with this id is visible to the V1 projection: none is stored, or a
                stored trade's trader or market enrichment has not synced yet, so a trade a list just returned can
                become visible on a later request (#27581). Both carry error.code="not_found". The handler did not
                answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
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
            await self._with_raw_response.get_large_trade(
                id_, x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def get_whale_trade(
        self, id_: str, *, if_none_match: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1WhaleTradesResponseGetWhaleTrade:
        """Returns one whale trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.
        Deprecated alias of GET /api/v1/large-trades/{id}, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed whale trade id.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Whale trade

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, no large trade with this id is visible to the V1 projection: none is stored, or a
                stored trade's trader or market enrichment has not synced yet, so a trade a list just returned can
                become visible on a later request (#27581). Both carry error.code="not_found". The handler did not
                answer inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the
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
            await self._with_raw_response.get_whale_trade(
                id_, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def list_large_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesCounterpartiesExecutionsResponse:
        """Returns a bounded execution page from the immutable snapshot emitted by large-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty execution page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_large_trade_counterparty_executions(
                id_,
                snapshot_id,
                cursor=cursor,
                limit=limit,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    async def list_large_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesCounterpartiesExecutionsMakersResponse:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty maker page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_large_trade_counterparty_makers(
                id_, execution_id, snapshot_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def list_large_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesHistoryResponse:
        """Returns historical large trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. POINT IN TIME: signal_score, trader.grade and the min_grade
        filter carry today's values on every row however old, so a backtest that selects by them selects wallets on what
        they did after the trade. The point-in-time fields are recorded_signal_score (from 2026-08-03T11:59Z; null
        before, and never backfilled, because the trader statistics it reads at insert were not kept for older rows) and
        trader.grade_at_trade with trader.grade_at_trade_status (from 2026-09-19T23:00Z; unknown before). CAPTURE RULES
        changed over the archive's life: rows before 2026-02-02 are sparse (at most a few hundred a month); from
        2026-02-02 the floor was 3,000 USD (1.4% of rows through 2026-07-05 are smaller) and trades at any price were
        kept; from 2026-07-06 a trade is kept at 10,000 USD or more (1,000 USD in earnings markets) and only when priced
        below 0.97 (0.99 in earnings markets). Pass min_size=10000 for one size rule across the whole range; monthly row
        counts still follow the sports calendar. Until 2026-07-17 one match could be stored twice, once per wallet: from
        2026-05-01 to 2026-07-17, 27.7% of rows at 10,000 USD or more share a transaction and market with another stored
        wallet, almost always a Yes buyer and a No buyer filled against each other. From 2026-07-18 a row is the taker's
        side only. Before 2026-05 the transaction hash is mostly absent, so the share cannot be measured there. From
        2026-09-23 a fill must ALSO be at least 0.1% of its market's recorded traded volume, Polymarket's own share
        count, so a $10,000 print that lands in a market which has already traded tens of millions of shares is no
        longer kept; rows written before that date were not re-filtered. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD. The capture floor was 3,000 USD before 2026-07-06 and 10,000 USD from
                then (1,000 USD in earnings markets), so 10000 gives one size rule across the whole archive. From
                2026-09-23 a fill must also be at least 0.1% of its market's recorded traded volume (Polymarket's own
                share count); rows written before that date were not re-filtered.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, username, or trd_-prefixed trader ID,
                resolved against the traders table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade), not at trade time. On a historical window it
                selects wallets by a grade they may have earned after the trade; for a point-in-time rule filter on
                trader.grade_at_trade instead. A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Historical large trade replay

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
            await self._with_raw_response.list_large_trade_history(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                condition_id=condition_id,
                trader=trader,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                platform=platform,
                from_=from_,
                to=to,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_large_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1LargeTradesResponse:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. The response adds a top-level ``data_quality`` object beside ``data``, grouping alert, trade,
        trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid`` is reported
        as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the
        ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the answer holds only
        the trades recorded after the one you name, and with If-None-Match a poll that finds none is 304 with an empty
        body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of large trades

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
            await self._with_raw_response.list_large_trades(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                since=since,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_whale_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesCounterpartiesExecutionsResponse:
        """Returns a bounded execution page from the immutable snapshot emitted by whale-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty execution page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_whale_trade_counterparty_executions(
                id_,
                snapshot_id,
                cursor=cursor,
                limit=limit,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    async def list_whale_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers, kept live until its sunset on
        2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745,
        2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy
        (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the
        path answers 410 Gone with error.code endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Counterparty maker page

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
                Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27304): the large trade is real but its market is outside product
                scope -- 0xinsider serves sports and esports markets only. This is terminal: stop requesting this trade.
                Without error.reason, either no large trade with this id is visible to the V1 projection (none is
                stored, or a stored trade's enrichment has not synced yet), or snapshot_id names no stored counterparty
                snapshot, or a snapshot of another trade: read the trade's detail for its current snapshot_id and
                restart from there (#27581). Both carry error.code="not_found". Rate limit exceeded. Three independent
                budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated
                route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is
                counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers
                405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2)
                On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any
                item is executed. A batch with N requested items costs N item units, including duplicate and invalid
                items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item
                work a key can buy through the request limiter at all: a caller may spend their plan's entire request
                minute on full 25-item batches without the item budget being what stops them. The REQUEST budget is the
                effective ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id -- which is why error.reason, not error.code, is the discriminator. ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_whale_trade_counterparty_makers(
                id_, execution_id, snapshot_id, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def list_whale_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesHistoryResponse:
        """Returns historical whale trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. Deprecated alias of GET /api/v1/large-trades/history, kept
        live until its sunset on 2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC
        9745, 2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning
        policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after
        which the path answers 410 Gone with error.code endpoint_retired. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, or username resolved against the traders
                table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Historical whale trade replay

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
            await self._with_raw_response.list_whale_trade_history(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                condition_id=condition_id,
                trader=trader,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                platform=platform,
                from_=from_,
                to=to,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def list_whale_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WhaleTradesResponse:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. Deprecated alias of GET /api/v1/large-trades, kept live until its sunset on 2027-02-01
        (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a
        ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``).
        ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with
        error.code endpoint_retired. The response adds a top-level ``data_quality`` object beside ``data``, grouping
        alert, trade, trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid``
        is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are
        part of the ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the
        answer holds only the trades recorded after the one you name, and with If-None-Match a poll that finds none is
        304 with an empty body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade). A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of whale trades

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
            await self._with_raw_response.list_whale_trades(
                limit=limit,
                cursor=cursor,
                min_size=min_size,
                category=category,
                min_grade=min_grade,
                suspicious_only=suspicious_only,
                min_market_volume_share=min_market_volume_share,
                sort=sort,
                since=since,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLargeTradesWithRawResponse:
        return self._with_raw_response


class LargeTradesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_large_trade(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesResponseGetLargeTrade, GetLargeTradeErrorBody]:
        """Returns one large trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed large trade id.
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
            url_template=self._server.default("/api/v1/large-trades/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LargeTradesResponseGetLargeTrade],
            error_mapper=get_large_trade_error_mapper,
            request_options=request_options,
        )

    def get_whale_trade(
        self, id_: str, *, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WhaleTradesResponseGetWhaleTrade, GetWhaleTradeErrorBody]:
        """Returns one whale trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.
        Deprecated alias of GET /api/v1/large-trades/{id}, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed whale trade id.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/whale-trades/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[str | None]("If-None-Match", if_none_match)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WhaleTradesResponseGetWhaleTrade],
            error_mapper=get_whale_trade_error_mapper,
            request_options=request_options,
        )

    def list_large_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesCounterpartiesExecutionsResponse, ListLargeTradeCounterpartyExecutionsErrorBody]:
        """Returns a bounded execution page from the immutable snapshot emitted by large-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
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
            url_template=self._server.default("/api/v1/large-trades/{id}/counterparties/executions"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LargeTradesCounterpartiesExecutionsResponse],
            error_mapper=list_large_trade_counterparty_executions_error_mapper,
            request_options=request_options,
        )

    def list_large_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse, ListLargeTradeCounterpartyMakersErrorBody]:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers"
            ),
            path_params=[param[str]("id", id_), param[str]("execution_id", execution_id)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse],
            error_mapper=list_large_trade_counterparty_makers_error_mapper,
            request_options=request_options,
        )

    def list_large_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesHistoryResponse, ListLargeTradeHistoryErrorBody]:
        """Returns historical large trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. POINT IN TIME: signal_score, trader.grade and the min_grade
        filter carry today's values on every row however old, so a backtest that selects by them selects wallets on what
        they did after the trade. The point-in-time fields are recorded_signal_score (from 2026-08-03T11:59Z; null
        before, and never backfilled, because the trader statistics it reads at insert were not kept for older rows) and
        trader.grade_at_trade with trader.grade_at_trade_status (from 2026-09-19T23:00Z; unknown before). CAPTURE RULES
        changed over the archive's life: rows before 2026-02-02 are sparse (at most a few hundred a month); from
        2026-02-02 the floor was 3,000 USD (1.4% of rows through 2026-07-05 are smaller) and trades at any price were
        kept; from 2026-07-06 a trade is kept at 10,000 USD or more (1,000 USD in earnings markets) and only when priced
        below 0.97 (0.99 in earnings markets). Pass min_size=10000 for one size rule across the whole range; monthly row
        counts still follow the sports calendar. Until 2026-07-17 one match could be stored twice, once per wallet: from
        2026-05-01 to 2026-07-17, 27.7% of rows at 10,000 USD or more share a transaction and market with another stored
        wallet, almost always a Yes buyer and a No buyer filled against each other. From 2026-07-18 a row is the taker's
        side only. Before 2026-05 the transaction hash is mostly absent, so the share cannot be measured there. From
        2026-09-23 a fill must ALSO be at least 0.1% of its market's recorded traded volume, Polymarket's own share
        count, so a $10,000 print that lands in a market which has already traded tens of millions of shares is no
        longer kept; rows written before that date were not re-filtered. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD. The capture floor was 3,000 USD before 2026-07-06 and 10,000 USD from
                then (1,000 USD in earnings markets), so 10000 gives one size rule across the whole archive. From
                2026-09-23 a fill must also be at least 0.1% of its market's recorded traded volume (Polymarket's own
                share count); rows written before that date were not re-filtered.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, username, or trd_-prefixed trader ID,
                resolved against the traders table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade), not at trade time. On a historical window it
                selects wallets by a grade they may have earned after the trade; for a point-in-time rule filter on
                trader.grade_at_trade instead. A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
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
            url_template=self._server.default("/api/v1/large-trades/history"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("condition_id", condition_id),
                param[str | None]("trader", trader),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[PlatformOrStr | None]("platform", platform),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LargeTradesHistoryResponse],
            error_mapper=list_large_trade_history_error_mapper,
            request_options=request_options,
        )

    def list_large_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesResponse, ListLargeTradesErrorBody]:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. The response adds a top-level ``data_quality`` object beside ``data``, grouping alert, trade,
        trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid`` is reported
        as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the
        ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the answer holds only
        the trades recorded after the one you name, and with If-None-Match a poll that finds none is 304 with an empty
        body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/large-trades"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
                param[str | None]("since", since),
            ],
            headers=[param[str | None]("If-None-Match", if_none_match)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1LargeTradesResponse],
            error_mapper=list_large_trades_error_mapper,
            request_options=request_options,
        )

    def list_whale_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsResponse, ListWhaleTradeCounterpartyExecutionsErrorBody]:
        """Returns a bounded execution page from the immutable snapshot emitted by whale-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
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
            url_template=self._server.default("/api/v1/whale-trades/{id}/counterparties/executions"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WhaleTradesCounterpartiesExecutionsResponse],
            error_mapper=list_whale_trade_counterparty_executions_error_mapper,
            request_options=request_options,
        )

    def list_whale_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse, ListWhaleTradeCounterpartyMakersErrorBody]:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers, kept live until its sunset on
        2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745,
        2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy
        (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the
        path answers 410 Gone with error.code endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/whale-trades/{id}/counterparties/executions/{execution_id}/makers"
            ),
            path_params=[param[str]("id", id_), param[str]("execution_id", execution_id)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse],
            error_mapper=list_whale_trade_counterparty_makers_error_mapper,
            request_options=request_options,
        )

    def list_whale_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesHistoryResponse, ListWhaleTradeHistoryErrorBody]:
        """Returns historical whale trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. Deprecated alias of GET /api/v1/large-trades/history, kept
        live until its sunset on 2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC
        9745, 2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning
        policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after
        which the path answers 410 Gone with error.code endpoint_retired. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, or username resolved against the traders
                table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/whale-trades/history"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("condition_id", condition_id),
                param[str | None]("trader", trader),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[PlatformOrStr | None]("platform", platform),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
            ],
            headers=[param[str | None]("If-None-Match", if_none_match)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WhaleTradesHistoryResponse],
            error_mapper=list_whale_trade_history_error_mapper,
            request_options=request_options,
        )

    def list_whale_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesResponse, ListWhaleTradesErrorBody]:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. Deprecated alias of GET /api/v1/large-trades, kept live until its sunset on 2027-02-01
        (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a
        ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``).
        ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with
        error.code endpoint_retired. The response adds a top-level ``data_quality`` object beside ``data``, grouping
        alert, trade, trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid``
        is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are
        part of the ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the
        answer holds only the trades recorded after the one you name, and with If-None-Match a poll that finds none is
        304 with an empty body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade). A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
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
            url_template=self._server.default("/api/v1/whale-trades"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
                param[str | None]("since", since),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WhaleTradesResponse],
            error_mapper=list_whale_trades_error_mapper,
            request_options=request_options,
        )


class AsyncLargeTradesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_large_trade(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesResponseGetLargeTrade, GetLargeTradeErrorBody]:
        """Returns one large trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed large trade id.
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
            url_template=self._server.default("/api/v1/large-trades/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LargeTradesResponseGetLargeTrade],
            error_mapper=get_large_trade_error_mapper,
            request_options=request_options,
        )

    async def get_whale_trade(
        self, id_: str, *, if_none_match: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WhaleTradesResponseGetWhaleTrade, GetWhaleTradeErrorBody]:
        """Returns one whale trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.
        Deprecated alias of GET /api/v1/large-trades/{id}, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Raw whale_alerts.id or wt_-prefixed whale trade id.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/whale-trades/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[str | None]("If-None-Match", if_none_match)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WhaleTradesResponseGetWhaleTrade],
            error_mapper=get_whale_trade_error_mapper,
            request_options=request_options,
        )

    async def list_large_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesCounterpartiesExecutionsResponse, ListLargeTradeCounterpartyExecutionsErrorBody]:
        """Returns a bounded execution page from the immutable snapshot emitted by large-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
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
            url_template=self._server.default("/api/v1/large-trades/{id}/counterparties/executions"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LargeTradesCounterpartiesExecutionsResponse],
            error_mapper=list_large_trade_counterparty_executions_error_mapper,
            request_options=request_options,
        )

    async def list_large_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse, ListLargeTradeCounterpartyMakersErrorBody]:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages.

        Args:
            id_: Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the large trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers"
            ),
            path_params=[param[str]("id", id_), param[str]("execution_id", execution_id)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse],
            error_mapper=list_large_trade_counterparty_makers_error_mapper,
            request_options=request_options,
        )

    async def list_large_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesHistoryResponse, ListLargeTradeHistoryErrorBody]:
        """Returns historical large trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. POINT IN TIME: signal_score, trader.grade and the min_grade
        filter carry today's values on every row however old, so a backtest that selects by them selects wallets on what
        they did after the trade. The point-in-time fields are recorded_signal_score (from 2026-08-03T11:59Z; null
        before, and never backfilled, because the trader statistics it reads at insert were not kept for older rows) and
        trader.grade_at_trade with trader.grade_at_trade_status (from 2026-09-19T23:00Z; unknown before). CAPTURE RULES
        changed over the archive's life: rows before 2026-02-02 are sparse (at most a few hundred a month); from
        2026-02-02 the floor was 3,000 USD (1.4% of rows through 2026-07-05 are smaller) and trades at any price were
        kept; from 2026-07-06 a trade is kept at 10,000 USD or more (1,000 USD in earnings markets) and only when priced
        below 0.97 (0.99 in earnings markets). Pass min_size=10000 for one size rule across the whole range; monthly row
        counts still follow the sports calendar. Until 2026-07-17 one match could be stored twice, once per wallet: from
        2026-05-01 to 2026-07-17, 27.7% of rows at 10,000 USD or more share a transaction and market with another stored
        wallet, almost always a Yes buyer and a No buyer filled against each other. From 2026-07-18 a row is the taker's
        side only. Before 2026-05 the transaction hash is mostly absent, so the share cannot be measured there. From
        2026-09-23 a fill must ALSO be at least 0.1% of its market's recorded traded volume, Polymarket's own share
        count, so a $10,000 print that lands in a market which has already traded tens of millions of shares is no
        longer kept; rows written before that date were not re-filtered. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD. The capture floor was 3,000 USD before 2026-07-06 and 10,000 USD from
                then (1,000 USD in earnings markets), so 10000 gives one size rule across the whole archive. From
                2026-09-23 a fill must also be at least 0.1% of its market's recorded traded volume (Polymarket's own
                share count); rows written before that date were not re-filtered.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, username, or trd_-prefixed trader ID,
                resolved against the traders table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade), not at trade time. On a historical window it
                selects wallets by a grade they may have earned after the trade; for a point-in-time rule filter on
                trader.grade_at_trade instead. A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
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
            url_template=self._server.default("/api/v1/large-trades/history"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("condition_id", condition_id),
                param[str | None]("trader", trader),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[PlatformOrStr | None]("platform", platform),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LargeTradesHistoryResponse],
            error_mapper=list_large_trade_history_error_mapper,
            request_options=request_options,
        )

    async def list_large_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1LargeTradesResponse, ListLargeTradesErrorBody]:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. The response adds a top-level ``data_quality`` object beside ``data``, grouping alert, trade,
        trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid`` is reported
        as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the
        ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the answer holds only
        the trades recorded after the one you name, and with If-None-Match a poll that finds none is 304 with an empty
        body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/large-trades"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
                param[str | None]("since", since),
            ],
            headers=[param[str | None]("If-None-Match", if_none_match)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1LargeTradesResponse],
            error_mapper=list_large_trades_error_mapper,
            request_options=request_options,
        )

    async def list_whale_trade_counterparty_executions(
        self,
        id_: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsResponse, ListWhaleTradeCounterpartyExecutionsErrorBody]:
        """Returns a bounded execution page from the immutable snapshot emitted by whale-trade detail. A stale or
        changed snapshot returns a cursor-expired error so clients restart from detail. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions, kept live until its sunset on 2027-02-01 (#16304, #29351);
        every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a ``Link`` to the
        successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``). ``Sunset: Mon, 01
        Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with error.code
        endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.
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
            url_template=self._server.default("/api/v1/whale-trades/{id}/counterparties/executions"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WhaleTradesCounterpartiesExecutionsResponse],
            error_mapper=list_whale_trade_counterparty_executions_error_mapper,
            request_options=request_options,
        )

    async def list_whale_trade_counterparty_makers(
        self,
        id_: str,
        execution_id: str,
        snapshot_id: str,
        *,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse, ListWhaleTradeCounterpartyMakersErrorBody]:
        """Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution
        denominator across pages. Deprecated alias of GET
        /api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers, kept live until its sunset on
        2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745,
        2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy
        (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the
        path answers 410 Gone with error.code endpoint_retired.

        Args:
            id_: Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id.
            execution_id: Counterparty execution ID from the parent response.
            snapshot_id: Counterparty snapshot ID from the whale trade detail response.
            cursor: Opaque cursor from the previous response's next_cursor.
            limit: Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/api/v1/whale-trades/{id}/counterparties/executions/{execution_id}/makers"
            ),
            path_params=[param[str]("id", id_), param[str]("execution_id", execution_id)],
            query_params=[
                param[str]("snapshot_id", snapshot_id),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse],
            error_mapper=list_whale_trade_counterparty_makers_error_mapper,
            request_options=request_options,
        )

    async def list_whale_trade_history(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        condition_id: str | None = None,
        trader: str | None = None,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        platform: PlatformOrStr | None = None,
        from_: RFC3339DateTime | None = None,
        to: RFC3339DateTime | None = None,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesHistoryResponse, ListWhaleTradeHistoryErrorBody]:
        """Returns historical whale trades from local whale_alerts rows, not request-time provider fetches. Filter by
        condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All
        filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are
        ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort
        completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored
        trade on any other market is left out before LIMIT. Deprecated alias of GET /api/v1/large-trades/history, kept
        live until its sunset on 2027-02-01 (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC
        9745, 2026-09-23T03:00:00Z) and a ``Link`` to the successor (``rel="successor-version"``) and to the versioning
        policy (``rel="deprecation"``). ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after
        which the path answers 410 Gone with error.code endpoint_retired. The response adds a top-level ``data_quality``
        object beside ``data``, grouping alert, trade, trader, ranking, market, and volume fields by their database
        writer. ``whale_alerts.inserted_xid`` is reported as unknown because it is a transaction identifier rather than
        a timestamp. Its stored clocks are part of the ETag; ``meta`` continues to hold transport cache facts.

        Args:
            limit: Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a
                query parameter.
            min_size: Minimum trade size in USD.
            condition_id: Exact raw provider condition_id. Unknown markets return an empty list.
            trader: Trader wallet address, timestamp-suffixed wallet alias, or username resolved against the traders
                table. Unknown traders return an empty list.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            platform: Filter by whale_alerts.platform. all is equivalent to omitted.
            from_: Inclusive RFC3339 lower bound on whale_alerts.traded_at.
            to: Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor
                is bound to the order it was minted in, so a continuation cannot cross from one order into the other.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/whale-trades/history"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("condition_id", condition_id),
                param[str | None]("trader", trader),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[PlatformOrStr | None]("platform", platform),
                param[RFC3339DateTime | None]("from", from_),
                param[RFC3339DateTime | None]("to", to),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
            ],
            headers=[param[str | None]("If-None-Match", if_none_match)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WhaleTradesHistoryResponse],
            error_mapper=list_whale_trade_history_error_mapper,
            request_options=request_options,
        )

    async def list_whale_trades(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_size: float | None = 5000.0,
        category: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        suspicious_only: bool | None = False,
        min_market_volume_share: float | None = None,
        sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT,
        since: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WhaleTradesResponse, ListWhaleTradesErrorBody]:
        """Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category,
        trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed
        limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest
        first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and
        esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not
        returned by since. Deprecated alias of GET /api/v1/large-trades, kept live until its sunset on 2027-02-01
        (#16304, #29351); every response carries ``Deprecation: @1790132400`` (RFC 9745, 2026-09-23T03:00:00Z) and a
        ``Link`` to the successor (``rel="successor-version"``) and to the versioning policy (``rel="deprecation"``).
        ``Sunset: Mon, 01 Feb 2027 00:00:00 GMT`` (RFC 8594) names that date, after which the path answers 410 Gone with
        error.code endpoint_retired. The response adds a top-level ``data_quality`` object beside ``data``, grouping
        alert, trade, trader, ranking, market, and volume fields by their database writer. ``whale_alerts.inserted_xid``
        is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are
        part of the ETag; ``meta`` continues to hold transport cache facts. Pass since to poll for new trades: the
        answer holds only the trades recorded after the one you name, and with If-None-Match a poll that finds none is
        304 with an empty body.

        Args:
            limit: Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            min_size: Minimum trade size in USD.
            category: Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches
                every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its
                bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param
                category and names the accepted buckets.
            min_grade: Minimum trader grade as of today (trader.grade). A means S or A, B means S, A or B.
            suspicious_only: When true, return only rows with persisted suspicion_score >= 60. The filter is applied
                before SQL-backed limit + 1 pagination.
            min_market_volume_share: Keep only trades whose market_volume_share is known and at least this. A fraction,
                not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is
                never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.
            sort: Order of the returned page. recent is newest first and is the default. market_volume_share ranks by
                each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable
                last. That ranking reads the last 30 days, because the share is computed for each request and an
                unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order
                it was minted in, so a continuation cannot cross from one order into the other.
            since: Return only the trades recorded after this one. Pass the id of a large trade this API returned
                (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor
                pages within it. After means commit order: a trade recorded late with an earlier traded_at is still
                returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To
                poll, send the id of the first trade on the first page of your last answer that had trades, with
                If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an
                empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that
                names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since;
                request the list without since and continue from its first trade.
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
            url_template=self._server.default("/api/v1/whale-trades"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_size", min_size),
                param[str | None]("category", category),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[bool | None]("suspicious_only", suspicious_only),
                param[float | None]("min_market_volume_share", min_market_volume_share),
                param[Sort0XinsiderComLargeTradesApiOrStr | None]("sort", sort),
                param[str | None]("since", since),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WhaleTradesResponse],
            error_mapper=list_whale_trades_error_mapper,
            request_options=request_options,
        )
