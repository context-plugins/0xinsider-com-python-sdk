from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.account import Account
from .apis.combos import Combos
from .apis.content import Content
from .apis.events import Events
from .apis.games import Games
from .apis.insider_radar import InsiderRadar
from .apis.large_positions import LargePositions
from .apis.large_trades import LargeTrades
from .apis.leaderboard import Leaderboard
from .apis.markets import Markets
from .apis.mcp import Mcp
from .apis.onboarding import Onboarding
from .apis.pick_of_the_day_api import PickOfTheDayApi
from .apis.positions import Positions
from .apis.reports import Reports
from .apis.streaming import Streaming
from .apis.suspicious_trades import SuspiciousTrades
from .apis.system import System
from .apis.traders import Traders
from .apis.usage_api import UsageApi
from .apis.webhooks_api import WebhooksApi
from .auth import AuthSchemes, Oauth2Scope
from .base_client import DEFAULT_TIMEOUT, BaseXinsiderCom0Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AuthorizationCodeCredentials,
    AuthorizationCodeCredentialsOrDict,
    AuthorizationCodeTokenSource,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    OAuth2RefreshableScheme,
    RawClient,
    RefreshableTokenSource,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    client_secret_basic,
    param,
)
from .server.server_config import ServerConfigOrDict


class XinsiderCom0Client(BaseXinsiderCom0Client[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
        oauth2: AuthorizationCodeCredentialsOrDict[Oauth2Scope] | None = None,
        oauth2_token_source: RefreshableTokenSource[AuthorizationCodeCredentials[Oauth2Scope]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            oauth2=(
                OAuth2RefreshableScheme(
                    credentials=AuthorizationCodeCredentials[Oauth2Scope].coerce(
                        oauth2, default_scopes=["read", "webhooks", "export", "usage"]
                    ),
                    source=(
                        oauth2_token_source
                        if oauth2_token_source is not None
                        else AuthorizationCodeTokenSource[Oauth2Scope](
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
    def account(self) -> Account:
        return Account(self._raw_client, self._server, self._auth)

    @cached_property
    def combos(self) -> Combos:
        return Combos(self._raw_client, self._server, self._auth)

    @cached_property
    def content(self) -> Content:
        return Content(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> Events:
        return Events(self._raw_client, self._server, self._auth)

    @cached_property
    def games(self) -> Games:
        return Games(self._raw_client, self._server, self._auth)

    @cached_property
    def insider_radar(self) -> InsiderRadar:
        return InsiderRadar(self._raw_client, self._server, self._auth)

    @cached_property
    def large_positions(self) -> LargePositions:
        return LargePositions(self._raw_client, self._server, self._auth)

    @cached_property
    def large_trades(self) -> LargeTrades:
        return LargeTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def leaderboard(self) -> Leaderboard:
        return Leaderboard(self._raw_client, self._server, self._auth)

    @cached_property
    def mcp(self) -> Mcp:
        return Mcp(self._raw_client, self._server, self._auth)

    @cached_property
    def markets(self) -> Markets:
        return Markets(self._raw_client, self._server, self._auth)

    @cached_property
    def onboarding(self) -> Onboarding:
        return Onboarding(self._raw_client, self._server)

    @cached_property
    def pick_of_the_day_api(self) -> PickOfTheDayApi:
        return PickOfTheDayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def positions(self) -> Positions:
        return Positions(self._raw_client, self._server, self._auth)

    @cached_property
    def reports(self) -> Reports:
        return Reports(self._raw_client, self._server, self._auth)

    @cached_property
    def streaming(self) -> Streaming:
        return Streaming(self._raw_client, self._server, self._auth)

    @cached_property
    def suspicious_trades(self) -> SuspiciousTrades:
        return SuspiciousTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def system(self) -> System:
        return System(self._raw_client, self._server)

    @cached_property
    def traders(self) -> Traders:
        return Traders(self._raw_client, self._server, self._auth)

    @cached_property
    def usage_api(self) -> UsageApi:
        return UsageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_api(self) -> WebhooksApi:
        return WebhooksApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = XinsiderCom0Client
