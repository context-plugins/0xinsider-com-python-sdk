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
from ..errors.get_account_identity_error import GetAccountIdentityErrorBody, get_account_identity_error_mapper
from ..models.account_identity import AccountIdentity
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Account:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountWithRawResponse(client, server, auth)

    def get_account_identity(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AccountIdentity:
        """Returns caller-owned account and credential IDs, credential validity, paid-data entitlement and approved
        scopes. Null scopes mean full legacy developer-key access. Valid credentials can use this control-plane
        diagnostic path after paid access lapses; data routes still require active paid access. OAuth grants and named
        integration keys need read scope. Does not return credentials, payment details or personal contact details.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Authenticated account and credential identity.

        Raises:
            ApiError: Missing or invalid API key Account access denied Account is locked Rate limit exceeded. GET
                /api/v1/me and GET /api/v1/usage share a separate control-plane inspection bucket of 100 reads/minute
                per user; these diagnostics do not spend the primary request or monthly quota. Honor Retry-After and the
                RateLimit-* headers. The per-address budget also applies. Unexpected server error Redis-backed
                authenticated rate limiter unavailable; retry after the per-process outage cooldown ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_account_identity(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AccountWithRawResponse:
        return self._with_raw_response


class AsyncAccount:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountWithRawResponse(client, server, auth)

    async def get_account_identity(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AccountIdentity:
        """Returns caller-owned account and credential IDs, credential validity, paid-data entitlement and approved
        scopes. Null scopes mean full legacy developer-key access. Valid credentials can use this control-plane
        diagnostic path after paid access lapses; data routes still require active paid access. OAuth grants and named
        integration keys need read scope. Does not return credentials, payment details or personal contact details.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Authenticated account and credential identity.

        Raises:
            ApiError: Missing or invalid API key Account access denied Account is locked Rate limit exceeded. GET
                /api/v1/me and GET /api/v1/usage share a separate control-plane inspection bucket of 100 reads/minute
                per user; these diagnostics do not spend the primary request or monthly quota. Honor Retry-After and the
                RateLimit-* headers. The per-address budget also applies. Unexpected server error Redis-backed
                authenticated rate limiter unavailable; retry after the per-process outage cooldown ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_account_identity(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAccountWithRawResponse:
        return self._with_raw_response


class AccountWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_account_identity(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountIdentity, GetAccountIdentityErrorBody]:
        """Returns caller-owned account and credential IDs, credential validity, paid-data entitlement and approved
        scopes. Null scopes mean full legacy developer-key access. Valid credentials can use this control-plane
        diagnostic path after paid access lapses; data routes still require active paid access. OAuth grants and named
        integration keys need read scope. Does not return credentials, payment details or personal contact details.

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
            url_template=self._server.default("/api/v1/me"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[AccountIdentity],
            error_mapper=get_account_identity_error_mapper,
            request_options=request_options,
        )


class AsyncAccountWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_account_identity(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AccountIdentity, GetAccountIdentityErrorBody]:
        """Returns caller-owned account and credential IDs, credential validity, paid-data entitlement and approved
        scopes. Null scopes mean full legacy developer-key access. Valid credentials can use this control-plane
        diagnostic path after paid access lapses; data routes still require active paid access. OAuth grants and named
        integration keys need read scope. Does not return credentials, payment details or personal contact details.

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
            url_template=self._server.default("/api/v1/me"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[AccountIdentity],
            error_mapper=get_account_identity_error_mapper,
            request_options=request_options,
        )
