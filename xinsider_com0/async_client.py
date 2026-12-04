from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import AsyncAccount
from .apis.combos import AsyncCombos
from .apis.content import AsyncContent
from .apis.events import AsyncEvents
from .apis.games import AsyncGames
from .apis.insider_radar import AsyncInsiderRadar
from .apis.large_positions import AsyncLargePositions
from .apis.large_trades import AsyncLargeTrades
from .apis.leaderboard import AsyncLeaderboard
from .apis.markets import AsyncMarkets
from .apis.mcp import AsyncMcp
from .apis.onboarding import AsyncOnboarding
from .apis.pick_of_the_day_api import AsyncPickOfTheDayApi
from .apis.positions import AsyncPositions
from .apis.reports import AsyncReports
from .apis.streaming import AsyncStreaming
from .apis.suspicious_trades import AsyncSuspiciousTrades
from .apis.system import AsyncSystem
from .apis.traders import AsyncTraders
from .apis.usage_api import AsyncUsageApi
from .apis.webhooks_api import AsyncWebhooksApi
from .auth import AsyncAuthSchemes, Oauth2Scope
from .base_client import DEFAULT_TIMEOUT, BaseXinsiderCom0Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncAuthorizationCodeCredentials,
    AsyncAuthorizationCodeCredentialsOrDict,
    AsyncAuthorizationCodeTokenSource,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncOAuth2RefreshableScheme,
    AsyncRawClient,
    AsyncRefreshableTokenSource,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    client_secret_basic,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncXinsiderCom0Client(BaseXinsiderCom0Client[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        oauth2: AsyncAuthorizationCodeCredentialsOrDict[Oauth2Scope] | None = None,
        oauth2_token_source: AsyncRefreshableTokenSource[AsyncAuthorizationCodeCredentials[Oauth2Scope]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "XinsiderCom0Client/1.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("XINSIDER_COM0_BEARER_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            oauth2=(
                AsyncOAuth2RefreshableScheme(
                    credentials=AsyncAuthorizationCodeCredentials[Oauth2Scope].coerce(
                        oauth2, default_scopes=["read", "webhooks", "export", "usage"]
                    ),
                    source=(
                        oauth2_token_source
                        if oauth2_token_source is not None
                        else AsyncAuthorizationCodeTokenSource[Oauth2Scope](
                            client=self._raw_client,
                            authorization_url=self._server.auth_server("/authorize"),
                            token_url=self._server.default("/oauth/token"),
                            refresh_url=self._server.default("/oauth/token"),
                            placement=client_secret_basic,
                        )
                    ),
                )
                if oauth2 is not None
                else UnconfiguredAuthScheme("oauth2")
            ),
        )

    @cached_property
    def account(self) -> AsyncAccount:
        return AsyncAccount(self._raw_client, self._server, self._auth)

    @cached_property
    def combos(self) -> AsyncCombos:
        return AsyncCombos(self._raw_client, self._server, self._auth)

    @cached_property
    def content(self) -> AsyncContent:
        return AsyncContent(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> AsyncEvents:
        return AsyncEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def games(self) -> AsyncGames:
        return AsyncGames(self._raw_client, self._server, self._auth)

    @cached_property
    def insider_radar(self) -> AsyncInsiderRadar:
        return AsyncInsiderRadar(self._raw_client, self._server, self._auth)

    @cached_property
    def large_positions(self) -> AsyncLargePositions:
        return AsyncLargePositions(self._raw_client, self._server, self._auth)

    @cached_property
    def large_trades(self) -> AsyncLargeTrades:
        return AsyncLargeTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def leaderboard(self) -> AsyncLeaderboard:
        return AsyncLeaderboard(self._raw_client, self._server, self._auth)

    @cached_property
    def mcp(self) -> AsyncMcp:
        return AsyncMcp(self._raw_client, self._server, self._auth)

    @cached_property
    def markets(self) -> AsyncMarkets:
        return AsyncMarkets(self._raw_client, self._server, self._auth)

    @cached_property
    def onboarding(self) -> AsyncOnboarding:
        return AsyncOnboarding(self._raw_client, self._server)

    @cached_property
    def pick_of_the_day_api(self) -> AsyncPickOfTheDayApi:
        return AsyncPickOfTheDayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def positions(self) -> AsyncPositions:
        return AsyncPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> AsyncReports:
        return AsyncReports(self._raw_client, self._server, self._auth)

    @cached_property
    def streaming(self) -> AsyncStreaming:
        return AsyncStreaming(self._raw_client, self._server, self._auth)

    @cached_property
    def suspicious_trades(self) -> AsyncSuspiciousTrades:
        return AsyncSuspiciousTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def system(self) -> AsyncSystem:
        return AsyncSystem(self._raw_client, self._server)

    @cached_property
    def traders(self) -> AsyncTraders:
        return AsyncTraders(self._raw_client, self._server, self._auth)

    @cached_property
    def usage_api(self) -> AsyncUsageApi:
        return AsyncUsageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> AsyncWebhooksApi:
        return AsyncWebhooksApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncXinsiderCom0Client
