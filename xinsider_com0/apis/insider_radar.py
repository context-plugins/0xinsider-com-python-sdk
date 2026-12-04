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
from ..errors.get_insider_radar_flag_error import GetInsiderRadarFlagErrorBody, get_insider_radar_flag_error_mapper
from ..errors.list_insider_radar_error import ListInsiderRadarErrorBody, list_insider_radar_error_mapper
from ..models.api_v1_insider_radar_response import ApiV1InsiderRadarResponse
from ..models.api_v1_insider_radar_response_get_insider_radar_flag import ApiV1InsiderRadarResponseGetInsiderRadarFlag
from ..models.enums.mode import Mode, ModeOrStr
from ..models.enums.severity import SeverityOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class InsiderRadar:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InsiderRadarWithRawResponse(client, server, auth)

    def get_insider_radar_flag(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1InsiderRadarResponseGetInsiderRadarFlag:
        """Deprecated alias of GET /api/v1/suspicious-trades/{id} (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. The envelope keeps object: radar_flag, so an integration
        that branches on it keeps working here. Returns one suspicious-trading radar flag by raw whale_alerts.id or the
        rf_-prefixed id emitted by list responses. A flag on a market outside sports and esports returns 404 not_found
        with error.reason=market_out_of_scope (#27305); stop requesting it.

        Args:
            id_: Raw whale_alerts.id or rf_-prefixed radar flag id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Radar flag

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27305): the flag is real but its market is outside product scope --
                0xinsider serves sports and esports markets only. This is terminal: stop requesting this flag. Without
                error.reason, no stored flag has this id. Both carry error.code="not_found". The handler did not answer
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
            self._with_raw_response.get_insider_radar_flag(
                id_, x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def list_insider_radar(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_suspicion: float | None = 0.0,
        severity: SeverityOrStr | None = None,
        mode: ModeOrStr | None = Mode.LIVE,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1InsiderRadarResponse:
        """Deprecated alias of GET /api/v1/suspicious-trades (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. Stored trades whose recorded suspicion score meets the
        live flag threshold. Evidence contains the scorer's stored signals. Cursor-paginated by suspicion score.
        mode=live (default) uses fresh cached pages; mode=stable pins pagination to one published scoring generation and
        returns cursor_expired when scores or filters change. Sports and esports markets only (#27305): a flag on a
        market outside product scope is not listed, and the detail route answers it 404 not_found with
        error.reason=market_out_of_scope.

        Args:
            limit: Maximum number of radar flags to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response.
            min_suspicion: Minimum suspicion score (0-100). The live flag floor of 60 also applies.
            severity: Compatible filter. flag selects live threshold crossings. watch returns no rows because no live
                watch policy exists.
            mode: Pagination mode. live (default) keeps the 120-second response cache; stable pins the walk to one
                published scoring generation and binds the cursor to the limit and filters.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Radar flags list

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
            self._with_raw_response.list_insider_radar(
                limit=limit,
                cursor=cursor,
                min_suspicion=min_suspicion,
                severity=severity,
                mode=mode,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> InsiderRadarWithRawResponse:
        return self._with_raw_response


class AsyncInsiderRadar:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInsiderRadarWithRawResponse(client, server, auth)

    async def get_insider_radar_flag(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1InsiderRadarResponseGetInsiderRadarFlag:
        """Deprecated alias of GET /api/v1/suspicious-trades/{id} (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. The envelope keeps object: radar_flag, so an integration
        that branches on it keeps working here. Returns one suspicious-trading radar flag by raw whale_alerts.id or the
        rf_-prefixed id emitted by list responses. A flag on a market outside sports and esports returns 404 not_found
        with error.reason=market_out_of_scope (#27305); stop requesting it.

        Args:
            id_: Raw whale_alerts.id or rf_-prefixed radar flag id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Radar flag

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found.
                error.reason="market_out_of_scope" (#27305): the flag is real but its market is outside product scope --
                0xinsider serves sports and esports markets only. This is terminal: stop requesting this flag. Without
                error.reason, no stored flag has this id. Both carry error.code="not_found". The handler did not answer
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
            await self._with_raw_response.get_insider_radar_flag(
                id_, x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def list_insider_radar(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_suspicion: float | None = 0.0,
        severity: SeverityOrStr | None = None,
        mode: ModeOrStr | None = Mode.LIVE,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1InsiderRadarResponse:
        """Deprecated alias of GET /api/v1/suspicious-trades (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. Stored trades whose recorded suspicion score meets the
        live flag threshold. Evidence contains the scorer's stored signals. Cursor-paginated by suspicion score.
        mode=live (default) uses fresh cached pages; mode=stable pins pagination to one published scoring generation and
        returns cursor_expired when scores or filters change. Sports and esports markets only (#27305): a flag on a
        market outside product scope is not listed, and the detail route answers it 404 not_found with
        error.reason=market_out_of_scope.

        Args:
            limit: Maximum number of radar flags to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response.
            min_suspicion: Minimum suspicion score (0-100). The live flag floor of 60 also applies.
            severity: Compatible filter. flag selects live threshold crossings. watch returns no rows because no live
                watch policy exists.
            mode: Pagination mode. live (default) keeps the 120-second response cache; stable pins the walk to one
                published scoring generation and binds the cursor to the limit and filters.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Radar flags list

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
            await self._with_raw_response.list_insider_radar(
                limit=limit,
                cursor=cursor,
                min_suspicion=min_suspicion,
                severity=severity,
                mode=mode,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncInsiderRadarWithRawResponse:
        return self._with_raw_response


class InsiderRadarWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_insider_radar_flag(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1InsiderRadarResponseGetInsiderRadarFlag, GetInsiderRadarFlagErrorBody]:
        """Deprecated alias of GET /api/v1/suspicious-trades/{id} (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. The envelope keeps object: radar_flag, so an integration
        that branches on it keeps working here. Returns one suspicious-trading radar flag by raw whale_alerts.id or the
        rf_-prefixed id emitted by list responses. A flag on a market outside sports and esports returns 404 not_found
        with error.reason=market_out_of_scope (#27305); stop requesting it.

        Args:
            id_: Raw whale_alerts.id or rf_-prefixed radar flag id.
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
            url_template=self._server.default("/api/v1/insider-radar/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1InsiderRadarResponseGetInsiderRadarFlag],
            error_mapper=get_insider_radar_flag_error_mapper,
            request_options=request_options,
        )

    def list_insider_radar(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_suspicion: float | None = 0.0,
        severity: SeverityOrStr | None = None,
        mode: ModeOrStr | None = Mode.LIVE,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1InsiderRadarResponse, ListInsiderRadarErrorBody]:
        """Deprecated alias of GET /api/v1/suspicious-trades (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. Stored trades whose recorded suspicion score meets the
        live flag threshold. Evidence contains the scorer's stored signals. Cursor-paginated by suspicion score.
        mode=live (default) uses fresh cached pages; mode=stable pins pagination to one published scoring generation and
        returns cursor_expired when scores or filters change. Sports and esports markets only (#27305): a flag on a
        market outside product scope is not listed, and the detail route answers it 404 not_found with
        error.reason=market_out_of_scope.

        Args:
            limit: Maximum number of radar flags to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response.
            min_suspicion: Minimum suspicion score (0-100). The live flag floor of 60 also applies.
            severity: Compatible filter. flag selects live threshold crossings. watch returns no rows because no live
                watch policy exists.
            mode: Pagination mode. live (default) keeps the 120-second response cache; stable pins the walk to one
                published scoring generation and binds the cursor to the limit and filters.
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
            url_template=self._server.default("/api/v1/insider-radar"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_suspicion", min_suspicion),
                param[SeverityOrStr | None]("severity", severity),
                param[ModeOrStr | None]("mode", mode),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1InsiderRadarResponse],
            error_mapper=list_insider_radar_error_mapper,
            request_options=request_options,
        )


class AsyncInsiderRadarWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_insider_radar_flag(
        self,
        id_: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1InsiderRadarResponseGetInsiderRadarFlag, GetInsiderRadarFlagErrorBody]:
        """Deprecated alias of GET /api/v1/suspicious-trades/{id} (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. The envelope keeps object: radar_flag, so an integration
        that branches on it keeps working here. Returns one suspicious-trading radar flag by raw whale_alerts.id or the
        rf_-prefixed id emitted by list responses. A flag on a market outside sports and esports returns 404 not_found
        with error.reason=market_out_of_scope (#27305); stop requesting it.

        Args:
            id_: Raw whale_alerts.id or rf_-prefixed radar flag id.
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
            url_template=self._server.default("/api/v1/insider-radar/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1InsiderRadarResponseGetInsiderRadarFlag],
            error_mapper=get_insider_radar_flag_error_mapper,
            request_options=request_options,
        )

    async def list_insider_radar(
        self,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        min_suspicion: float | None = 0.0,
        severity: SeverityOrStr | None = None,
        mode: ModeOrStr | None = Mode.LIVE,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1InsiderRadarResponse, ListInsiderRadarErrorBody]:
        """Deprecated alias of GET /api/v1/suspicious-trades (2026-09-23), kept live until its sunset on 2027-02-01
        (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the
        path answers 410 Gone with error.code endpoint_retired. Stored trades whose recorded suspicion score meets the
        live flag threshold. Evidence contains the scorer's stored signals. Cursor-paginated by suspicion score.
        mode=live (default) uses fresh cached pages; mode=stable pins pagination to one published scoring generation and
        returns cursor_expired when scores or filters change. Sports and esports markets only (#27305): a flag on a
        market outside product scope is not listed, and the detail route answers it 404 not_found with
        error.reason=market_out_of_scope.

        Args:
            limit: Maximum number of radar flags to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response.
            min_suspicion: Minimum suspicion score (0-100). The live flag floor of 60 also applies.
            severity: Compatible filter. flag selects live threshold crossings. watch returns no rows because no live
                watch policy exists.
            mode: Pagination mode. live (default) keeps the 120-second response cache; stable pins the walk to one
                published scoring generation and binds the cursor to the limit and filters.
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
            url_template=self._server.default("/api/v1/insider-radar"),
            query_params=[
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[float | None]("min_suspicion", min_suspicion),
                param[SeverityOrStr | None]("severity", severity),
                param[ModeOrStr | None]("mode", mode),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1InsiderRadarResponse],
            error_mapper=list_insider_radar_error_mapper,
            request_options=request_options,
        )
