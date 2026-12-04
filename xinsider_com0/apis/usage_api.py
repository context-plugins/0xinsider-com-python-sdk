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
from ..errors.get_usage_error import GetUsageErrorBody, get_usage_error_mapper
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..models.usage import Usage
from ..server.server import Server


class UsageApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UsageApiWithRawResponse(client, server, auth)

    def get_usage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Usage:
        """Returns the authenticated caller sliding-window request budget, UTC-day usage and monthly quota. This
        control-plane endpoint remains available for a valid credential after paid data access lapses and does not
        increment the primary Redis rate-limit counter, monthly quota or API usage table; it shares a separate 100
        reads/minute per-user inspection bucket with GET /api/v1/me. UTC-day totals use finalized quarter-hour rollups
        plus the disjoint raw interval through request time; unavailable rollup progress returns an error. Late
        accounting records retain their original UTC day when closed-period usage is read or the monthly budget is
        rebuilt. Current periods reflect persisted records and remain provisional; quota limits, prices and response
        fields are unchanged.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Usage budget and counters for the authenticated API key owner.

        Raises:
            ApiError: Missing or invalid API key Account access denied Account is locked Rate limit exceeded. GET
                /api/v1/me and GET /api/v1/usage share a separate control-plane inspection bucket of 100 reads/minute
                per user; these diagnostics do not spend the primary request or monthly quota. Honor Retry-After and the
                RateLimit-* headers. The per-address budget also applies. Unexpected server error Redis-backed
                authenticated rate limiter unavailable; retry after the per-process outage cooldown ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_usage(x_query_validation=x_query_validation, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> UsageApiWithRawResponse:
        return self._with_raw_response


class AsyncUsageApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUsageApiWithRawResponse(client, server, auth)

    async def get_usage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Usage:
        """Returns the authenticated caller sliding-window request budget, UTC-day usage and monthly quota. This
        control-plane endpoint remains available for a valid credential after paid data access lapses and does not
        increment the primary Redis rate-limit counter, monthly quota or API usage table; it shares a separate 100
        reads/minute per-user inspection bucket with GET /api/v1/me. UTC-day totals use finalized quarter-hour rollups
        plus the disjoint raw interval through request time; unavailable rollup progress returns an error. Late
        accounting records retain their original UTC day when closed-period usage is read or the monthly budget is
        rebuilt. Current periods reflect persisted records and remain provisional; quota limits, prices and response
        fields are unchanged.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Usage budget and counters for the authenticated API key owner.

        Raises:
            ApiError: Missing or invalid API key Account access denied Account is locked Rate limit exceeded. GET
                /api/v1/me and GET /api/v1/usage share a separate control-plane inspection bucket of 100 reads/minute
                per user; these diagnostics do not spend the primary request or monthly quota. Honor Retry-After and the
                RateLimit-* headers. The per-address budget also applies. Unexpected server error Redis-backed
                authenticated rate limiter unavailable; retry after the per-process outage cooldown ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_usage(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUsageApiWithRawResponse:
        return self._with_raw_response


class UsageApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_usage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Usage, GetUsageErrorBody]:
        """Returns the authenticated caller sliding-window request budget, UTC-day usage and monthly quota. This
        control-plane endpoint remains available for a valid credential after paid data access lapses and does not
        increment the primary Redis rate-limit counter, monthly quota or API usage table; it shares a separate 100
        reads/minute per-user inspection bucket with GET /api/v1/me. UTC-day totals use finalized quarter-hour rollups
        plus the disjoint raw interval through request time; unavailable rollup progress returns an error. Late
        accounting records retain their original UTC day when closed-period usage is read or the monthly budget is
        rebuilt. Current periods reflect persisted records and remain provisional; quota limits, prices and response
        fields are unchanged.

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
            url_template=self._server.default("/api/v1/usage"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[Usage],
            error_mapper=get_usage_error_mapper,
            request_options=request_options,
        )


class AsyncUsageApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_usage(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Usage, GetUsageErrorBody]:
        """Returns the authenticated caller sliding-window request budget, UTC-day usage and monthly quota. This
        control-plane endpoint remains available for a valid credential after paid data access lapses and does not
        increment the primary Redis rate-limit counter, monthly quota or API usage table; it shares a separate 100
        reads/minute per-user inspection bucket with GET /api/v1/me. UTC-day totals use finalized quarter-hour rollups
        plus the disjoint raw interval through request time; unavailable rollup progress returns an error. Late
        accounting records retain their original UTC day when closed-period usage is read or the monthly budget is
        rebuilt. Current periods reflect persisted records and remain provisional; quota limits, prices and response
        fields are unchanged.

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
            url_template=self._server.default("/api/v1/usage"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[Usage],
            error_mapper=get_usage_error_mapper,
            request_options=request_options,
        )
