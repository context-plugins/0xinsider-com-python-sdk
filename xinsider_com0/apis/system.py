from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_api_discovery_error import GetApiDiscoveryErrorBody, get_api_discovery_error_mapper
from ..errors.get_coverage_error import GetCoverageErrorBody, get_coverage_error_mapper
from ..errors.get_health_error import GetHealthErrorBody, get_health_error_mapper
from ..errors.get_platforms_error import GetPlatformsErrorBody, get_platforms_error_mapper
from ..errors.redirect_api_openapi_spec_error import (
    RedirectApiOpenapiSpecErrorBody,
    redirect_api_openapi_spec_error_mapper,
)
from ..models.api_v1_coverage_response import ApiV1CoverageResponse
from ..models.api_v1_health_response import ApiV1HealthResponse
from ..models.api_v1_platforms_response import ApiV1PlatformsResponse
from ..models.api_v1_response import ApiV1Response
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class System:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SystemWithRawResponse(client, server)

    def get_api_discovery(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1Response:
        """Unauthenticated API-origin discovery document pointing agents to the canonical API base URL, full docs,
        web-origin OpenAPI spec, health check, and the COMPLETE index of authenticated data routes.
        data.authenticated_routes is the whole authenticated route surface, not a sample: it carries every authenticated
        route this spec documents, so an agent that starts here never has to guess a path. The index is a
        hand-maintained const in backend/src/api_v1/discovery.rs kept in step with this spec by review; no automated
        check compares the two, so treat this spec as authoritative if they ever disagree.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API discovery document

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_discovery(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_coverage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1CoverageResponse:
        """Unauthenticated discovery endpoint that declares which V1 data surfaces the API serves for Polymarket, the
        one venue it covers. Every capability reports supported. Coverage is sports and esports markets only (#27299): a
        market outside them answers 404 not_found with error.reason market_out_of_scope, and a category filter outside
        them answers 400 bad_request with param category on the reads that filter by it: large trades and their history,
        large positions, the leaderboard, market search and explore, and sharp-money flows. GET /api/v1/positions and
        GET /api/v1/trader/{address}/categories do not refuse a category value (#27581). Canonical since #16315; GET
        /api/v1/platforms is its deprecated alias with the same body.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Polymarket coverage

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_coverage(x_query_validation=x_query_validation, request_options=request_options)
        )

    def get_health(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1HealthResponse:
        """Returns API health status. No authentication required. Limited to 120 requests per minute per IP.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Health status

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_health(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def get_platforms(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1PlatformsResponse:
        """Deprecated since #16315: use GET /api/v1/coverage, which serves the same body. This path stays live until its
        sunset on 2027-02-01 (#29351) and answers with Deprecation, Sunset and successor Link headers; from that date it
        answers 410 Gone with error.code endpoint_retired. Unauthenticated discovery endpoint that declares which V1
        data surfaces the API serves for Polymarket, the one venue it covers. Every capability reports supported.
        Coverage is sports and esports markets only (#27299): a market outside them answers 404 not_found with
        error.reason market_out_of_scope, and a category filter outside them answers 400 bad_request with param category
        on the reads that filter by it: large trades and their history, large positions, the leaderboard, market search
        and explore, and sharp-money flows. GET /api/v1/positions and GET /api/v1/trader/{address}/categories do not
        refuse a category value (#27581).

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Platform capability matrix

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_platforms(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def redirect_api_openapi_spec(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Unauthenticated API-origin compatibility redirect to the canonical web-origin OpenAPI JSON document at
        https://0xinsider.com/api/v1/openapi.json.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.redirect_api_openapi_spec(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SystemWithRawResponse:
        return self._with_raw_response


class AsyncSystem:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSystemWithRawResponse(client, server)

    async def get_api_discovery(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1Response:
        """Unauthenticated API-origin discovery document pointing agents to the canonical API base URL, full docs,
        web-origin OpenAPI spec, health check, and the COMPLETE index of authenticated data routes.
        data.authenticated_routes is the whole authenticated route surface, not a sample: it carries every authenticated
        route this spec documents, so an agent that starts here never has to guess a path. The index is a
        hand-maintained const in backend/src/api_v1/discovery.rs kept in step with this spec by review; no automated
        check compares the two, so treat this spec as authoritative if they ever disagree.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API discovery document

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_discovery(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_coverage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1CoverageResponse:
        """Unauthenticated discovery endpoint that declares which V1 data surfaces the API serves for Polymarket, the
        one venue it covers. Every capability reports supported. Coverage is sports and esports markets only (#27299): a
        market outside them answers 404 not_found with error.reason market_out_of_scope, and a category filter outside
        them answers 400 bad_request with param category on the reads that filter by it: large trades and their history,
        large positions, the leaderboard, market search and explore, and sharp-money flows. GET /api/v1/positions and
        GET /api/v1/trader/{address}/categories do not refuse a category value (#27581). Canonical since #16315; GET
        /api/v1/platforms is its deprecated alias with the same body.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Polymarket coverage

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_coverage(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_health(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1HealthResponse:
        """Returns API health status. No authentication required. Limited to 120 requests per minute per IP.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Health status

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_health(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def get_platforms(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1PlatformsResponse:
        """Deprecated since #16315: use GET /api/v1/coverage, which serves the same body. This path stays live until its
        sunset on 2027-02-01 (#29351) and answers with Deprecation, Sunset and successor Link headers; from that date it
        answers 410 Gone with error.code endpoint_retired. Unauthenticated discovery endpoint that declares which V1
        data surfaces the API serves for Polymarket, the one venue it covers. Every capability reports supported.
        Coverage is sports and esports markets only (#27299): a market outside them answers 404 not_found with
        error.reason market_out_of_scope, and a category filter outside them answers 400 bad_request with param category
        on the reads that filter by it: large trades and their history, large positions, the leaderboard, market search
        and explore, and sharp-money flows. GET /api/v1/positions and GET /api/v1/trader/{address}/categories do not
        refuse a category value (#27581).

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Platform capability matrix

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_platforms(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def redirect_api_openapi_spec(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Unauthenticated API-origin compatibility redirect to the canonical web-origin OpenAPI JSON document at
        https://0xinsider.com/api/v1/openapi.json.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                Unexpected server error ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.redirect_api_openapi_spec(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSystemWithRawResponse:
        return self._with_raw_response


class SystemWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_api_discovery(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1Response, GetApiDiscoveryErrorBody]:
        """Unauthenticated API-origin discovery document pointing agents to the canonical API base URL, full docs,
        web-origin OpenAPI spec, health check, and the COMPLETE index of authenticated data routes.
        data.authenticated_routes is the whole authenticated route surface, not a sample: it carries every authenticated
        route this spec documents, so an agent that starts here never has to guess a path. The index is a
        hand-maintained const in backend/src/api_v1/discovery.rs kept in step with this spec by review; no automated
        check compares the two, so treat this spec as authoritative if they ever disagree.

        Args:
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
            url_template=self._server.default("/api/v1"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=json_decoder[ApiV1Response],
            error_mapper=get_api_discovery_error_mapper,
            request_options=request_options,
        )

    def get_coverage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CoverageResponse, GetCoverageErrorBody]:
        """Unauthenticated discovery endpoint that declares which V1 data surfaces the API serves for Polymarket, the
        one venue it covers. Every capability reports supported. Coverage is sports and esports markets only (#27299): a
        market outside them answers 404 not_found with error.reason market_out_of_scope, and a category filter outside
        them answers 400 bad_request with param category on the reads that filter by it: large trades and their history,
        large positions, the leaderboard, market search and explore, and sharp-money flows. GET /api/v1/positions and
        GET /api/v1/trader/{address}/categories do not refuse a category value (#27581). Canonical since #16315; GET
        /api/v1/platforms is its deprecated alias with the same body.

        Args:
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
            url_template=self._server.default("/api/v1/coverage"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=json_decoder[ApiV1CoverageResponse],
            error_mapper=get_coverage_error_mapper,
            request_options=request_options,
        )

    def get_health(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1HealthResponse, GetHealthErrorBody]:
        """Returns API health status. No authentication required. Limited to 120 requests per minute per IP.

        Args:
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
            url_template=self._server.default("/api/v1/health"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            decoder=json_decoder[ApiV1HealthResponse],
            error_mapper=get_health_error_mapper,
            request_options=request_options,
        )

    def get_platforms(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PlatformsResponse, GetPlatformsErrorBody]:
        """Deprecated since #16315: use GET /api/v1/coverage, which serves the same body. This path stays live until its
        sunset on 2027-02-01 (#29351) and answers with Deprecation, Sunset and successor Link headers; from that date it
        answers 410 Gone with error.code endpoint_retired. Unauthenticated discovery endpoint that declares which V1
        data surfaces the API serves for Polymarket, the one venue it covers. Every capability reports supported.
        Coverage is sports and esports markets only (#27299): a market outside them answers 404 not_found with
        error.reason market_out_of_scope, and a category filter outside them answers 400 bad_request with param category
        on the reads that filter by it: large trades and their history, large positions, the leaderboard, market search
        and explore, and sharp-money flows. GET /api/v1/positions and GET /api/v1/trader/{address}/categories do not
        refuse a category value (#27581).

        Args:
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
            url_template=self._server.default("/api/v1/platforms"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=json_decoder[ApiV1PlatformsResponse],
            error_mapper=get_platforms_error_mapper,
            request_options=request_options,
        )

    def redirect_api_openapi_spec(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RedirectApiOpenapiSpecErrorBody]:
        """Unauthenticated API-origin compatibility redirect to the canonical web-origin OpenAPI JSON document at
        https://0xinsider.com/api/v1/openapi.json.

        Args:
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
            url_template=self._server.default("/api/v1/openapi.json"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=empty_response,
            error_mapper=redirect_api_openapi_spec_error_mapper,
            request_options=request_options,
        )


class AsyncSystemWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_api_discovery(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1Response, GetApiDiscoveryErrorBody]:
        """Unauthenticated API-origin discovery document pointing agents to the canonical API base URL, full docs,
        web-origin OpenAPI spec, health check, and the COMPLETE index of authenticated data routes.
        data.authenticated_routes is the whole authenticated route surface, not a sample: it carries every authenticated
        route this spec documents, so an agent that starts here never has to guess a path. The index is a
        hand-maintained const in backend/src/api_v1/discovery.rs kept in step with this spec by review; no automated
        check compares the two, so treat this spec as authoritative if they ever disagree.

        Args:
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
            url_template=self._server.default("/api/v1"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=async_json_decoder[ApiV1Response],
            error_mapper=get_api_discovery_error_mapper,
            request_options=request_options,
        )

    async def get_coverage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1CoverageResponse, GetCoverageErrorBody]:
        """Unauthenticated discovery endpoint that declares which V1 data surfaces the API serves for Polymarket, the
        one venue it covers. Every capability reports supported. Coverage is sports and esports markets only (#27299): a
        market outside them answers 404 not_found with error.reason market_out_of_scope, and a category filter outside
        them answers 400 bad_request with param category on the reads that filter by it: large trades and their history,
        large positions, the leaderboard, market search and explore, and sharp-money flows. GET /api/v1/positions and
        GET /api/v1/trader/{address}/categories do not refuse a category value (#27581). Canonical since #16315; GET
        /api/v1/platforms is its deprecated alias with the same body.

        Args:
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
            url_template=self._server.default("/api/v1/coverage"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=async_json_decoder[ApiV1CoverageResponse],
            error_mapper=get_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_health(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1HealthResponse, GetHealthErrorBody]:
        """Returns API health status. No authentication required. Limited to 120 requests per minute per IP.

        Args:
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
            url_template=self._server.default("/api/v1/health"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            decoder=async_json_decoder[ApiV1HealthResponse],
            error_mapper=get_health_error_mapper,
            request_options=request_options,
        )

    async def get_platforms(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PlatformsResponse, GetPlatformsErrorBody]:
        """Deprecated since #16315: use GET /api/v1/coverage, which serves the same body. This path stays live until its
        sunset on 2027-02-01 (#29351) and answers with Deprecation, Sunset and successor Link headers; from that date it
        answers 410 Gone with error.code endpoint_retired. Unauthenticated discovery endpoint that declares which V1
        data surfaces the API serves for Polymarket, the one venue it covers. Every capability reports supported.
        Coverage is sports and esports markets only (#27299): a market outside them answers 404 not_found with
        error.reason market_out_of_scope, and a category filter outside them answers 400 bad_request with param category
        on the reads that filter by it: large trades and their history, large positions, the leaderboard, market search
        and explore, and sharp-money flows. GET /api/v1/positions and GET /api/v1/trader/{address}/categories do not
        refuse a category value (#27581).

        Args:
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
            url_template=self._server.default("/api/v1/platforms"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=async_json_decoder[ApiV1PlatformsResponse],
            error_mapper=get_platforms_error_mapper,
            request_options=request_options,
        )

    async def redirect_api_openapi_spec(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RedirectApiOpenapiSpecErrorBody]:
        """Unauthenticated API-origin compatibility redirect to the canonical web-origin OpenAPI JSON document at
        https://0xinsider.com/api/v1/openapi.json.

        Args:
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
            url_template=self._server.default("/api/v1/openapi.json"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            decoder=async_empty_response,
            error_mapper=redirect_api_openapi_spec_error_mapper,
            request_options=request_options,
        )
