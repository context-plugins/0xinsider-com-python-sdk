from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.register_agent_error import RegisterAgentErrorBody, register_agent_error_mapper
from ..models.api_v1_agents_register_response import ApiV1AgentsRegisterResponse
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Onboarding:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = OnboardingWithRawResponse(client, server)

    def register_agent(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1AgentsRegisterResponse:
        """Self-serve agent onboarding: no account, no request body, no human step. Returns a sandbox API key
        (oxi_sk_test_...) and the path to live access. The key works only on the sandbox server
        (https://0xinsider.com/sandbox/api/v1), where it is optional: send it as Authorization: Bearer to exercise the
        credential path, and the sandbox answers a malformed key with the production 401. Nothing is stored, so the key
        cannot be listed or revoked and does not expire; register again for a new one. The live API answers a sandbox
        key with 401 invalid_api_key and error.reason sandbox_api_key. Live data needs an account with an active Pro
        subscription, and either an oxi_sk_live_ key from https://0xinsider.com/developers or an OAuth access token
        (https://0xinsider.com/auth.md). The request body is not read.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A new sandbox key. Every call returns a different key, with Cache-Control: private, no-store.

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
            self._with_raw_response.register_agent(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OnboardingWithRawResponse:
        return self._with_raw_response


class AsyncOnboarding:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncOnboardingWithRawResponse(client, server)

    async def register_agent(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1AgentsRegisterResponse:
        """Self-serve agent onboarding: no account, no request body, no human step. Returns a sandbox API key
        (oxi_sk_test_...) and the path to live access. The key works only on the sandbox server
        (https://0xinsider.com/sandbox/api/v1), where it is optional: send it as Authorization: Bearer to exercise the
        credential path, and the sandbox answers a malformed key with the production 401. Nothing is stored, so the key
        cannot be listed or revoked and does not expire; register again for a new one. The live API answers a sandbox
        key with 401 invalid_api_key and error.reason sandbox_api_key. Live data needs an account with an active Pro
        subscription, and either an oxi_sk_live_ key from https://0xinsider.com/developers or an OAuth access token
        (https://0xinsider.com/auth.md). The request body is not read.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A new sandbox key. Every call returns a different key, with Cache-Control: private, no-store.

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
            await self._with_raw_response.register_agent(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOnboardingWithRawResponse:
        return self._with_raw_response


class OnboardingWithRawResponse(BaseRawResponse[RawClient, Server]):
    def register_agent(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1AgentsRegisterResponse, RegisterAgentErrorBody]:
        """Self-serve agent onboarding: no account, no request body, no human step. Returns a sandbox API key
        (oxi_sk_test_...) and the path to live access. The key works only on the sandbox server
        (https://0xinsider.com/sandbox/api/v1), where it is optional: send it as Authorization: Bearer to exercise the
        credential path, and the sandbox answers a malformed key with the production 401. Nothing is stored, so the key
        cannot be listed or revoked and does not expire; register again for a new one. The live API answers a sandbox
        key with 401 invalid_api_key and error.reason sandbox_api_key. Live data needs an account with an active Pro
        subscription, and either an oxi_sk_live_ key from https://0xinsider.com/developers or an OAuth access token
        (https://0xinsider.com/auth.md). The request body is not read.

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
            http_method="POST",
            url_template=self._server.default("/api/v1/agents/register"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=json_decoder[ApiV1AgentsRegisterResponse],
            error_mapper=register_agent_error_mapper,
            request_options=request_options,
        )


class AsyncOnboardingWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def register_agent(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1AgentsRegisterResponse, RegisterAgentErrorBody]:
        """Self-serve agent onboarding: no account, no request body, no human step. Returns a sandbox API key
        (oxi_sk_test_...) and the path to live access. The key works only on the sandbox server
        (https://0xinsider.com/sandbox/api/v1), where it is optional: send it as Authorization: Bearer to exercise the
        credential path, and the sandbox answers a malformed key with the production 401. Nothing is stored, so the key
        cannot be listed or revoked and does not expire; register again for a new one. The live API answers a sandbox
        key with 401 invalid_api_key and error.reason sandbox_api_key. Live data needs an account with an active Pro
        subscription, and either an oxi_sk_live_ key from https://0xinsider.com/developers or an OAuth access token
        (https://0xinsider.com/auth.md). The request body is not read.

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
            http_method="POST",
            url_template=self._server.default("/api/v1/agents/register"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_json_decoder[ApiV1AgentsRegisterResponse],
            error_mapper=register_agent_error_mapper,
            request_options=request_options,
        )
