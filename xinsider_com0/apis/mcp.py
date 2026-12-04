from __future__ import annotations

from uuid import UUID, uuid4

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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_mcp_json_rpc_response_error import (
    CreateMcpJsonRpcResponseErrorBody,
    create_mcp_json_rpc_response_error_mapper,
)
from ..errors.open_mcp_event_stream_error import OpenMcpEventStreamErrorBody, open_mcp_event_stream_error_mapper
from ..models.api_v1_mcp_request import ApiV1McpRequest, ApiV1McpRequestDict
from ..models.api_v1_mcp_response import ApiV1McpResponse
from ..models.enums.mcp_protocol_version import McpProtocolVersionOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Mcp:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = McpWithRawResponse(client, server, auth)

    def create_mcp_json_rpc_response(
        self,
        body: ApiV1McpRequest | ApiV1McpRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1McpResponse:
        """Model Context Protocol (MCP) Streamable HTTP transport. Accepts one JSON-RPC 2.0 request or notification.
        ID-bearing initialize, ping, tools/list, and tools/call requests receive one same-ID JSON-RPC response. ID-less
        ping, notifications/initialized, and notifications/cancelled receive HTTP 202 with no body; other ID-less
        methods and unsolicited response messages receive HTTP 400 with no body. Unknown cancellation IDs are ignored;
        cancellation does not stop running tool work. Only tools/call is counted against the per-minute request budget,
        the monthly quota and pay-as-you-go usage; every other message, with or without a key, spends none of them and
        reports the per-IP budget in RateLimit-* (since 2026-10-18). Remote MCP exposes 55 read-only tools for public V1
        read operations: get_leaderboard, get_trader, batch_get_traders, get_large_trades, get_large_trade,
        get_large_trades_history, get_whale_trades, get_whale_trade, get_whale_trades_history, get_edge_hunter,
        list_games, get_game, get_market_flow, batch_get_market_flow, get_market_intel, batch_get_market_intel,
        get_sharp_money_flows, get_smart_money_flows, get_market_snapshot, get_suspicious_trades, get_suspicious_trade,
        get_insider_radar, get_insider_radar_flag, get_positions, get_position_timeline, get_position_timeline_by_id,
        search_markets, search_content, explore_markets, get_event_replay_since, list_webhooks, get_webhook,
        get_daily_report_snapshot, get_weekly_report_snapshot, get_monthly_report_snapshot, get_report,
        get_trader_export_snapshot, get_coverage, get_platforms, get_large_positions, get_trending_wallets,
        get_trader_pnl, get_pick_of_the_day, get_pick_of_the_day_ledger_entry, get_pick_of_the_day_archive,
        get_trader_context, get_trader_categories, get_trader_grade_at, get_market_holders, get_market_candles,
        get_combo_fills, get_combos_summary, get_combo, get_large_trade_counterparty_executions,
        get_large_trade_counterparty_makers. Webhook create/update/delete/verify/rotate operations are intentionally not
        exposed as remote MCP tools. The remote endpoint advertises tools only; it does not implement resources/list,
        resources/read, prompts/list, or prompts/get. Each tool dispatches to the matching /api/v1/* handler in-process
        so auth, rate limits, and payload shape match. initialize, notifications/initialized, ping and tools/list answer
        without a credential; tools/call (and any GET) need Authorization: Bearer with an OAuth 2.1 access token (see
        the oauth2 security scheme; a tool outside the token's scopes returns isError) or an API key, and without one
        answer HTTP 401 with a WWW-Authenticate challenge whose resource_metadata names the RFC 9728 document at
        /.well-known/oauth-protected-resource/api/v1/mcp. A key in a ?token= query parameter is rejected on every
        authenticated route (the public routes ignore it) with 401 invalid_api_key and error.reason api_key_in_query,
        because URLs land in shell history, browser history, and logs; a client that can only take a URL can run the
        @0xinsider/mcp stdio package. Mcp-Session-Id is minted on initialize and echoed on every response. Origin
        header, when present, is validated against the 0xinsider + localhost allowlist. tools/call arguments are
        validated against the tool's advertised inputSchema before anything runs: a non-object, an unknown key, a wrong
        type, an out-of-range number, a value outside an enum or an argument combination outside a oneOf answers a tool
        result with isError true whose text names the field, never a query built from the arguments that fit.

        Args:
            body: MCP JSON-RPC 2.0 request or notification envelope. Omit id for supported notifications.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize; echoed on every subsequent request.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            JSON-RPC response

        Raises:
            ApiError: JSON-RPC parse or invalid-request error. Unsupported ID-less methods and unsolicited responses
                have no body. Missing or invalid API key Active Pro subscription required. The key is valid but the
                account has no active Pro subscription; error.reason is subscription_inactive and error.message names
                the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Origin rejected or tier forbidden. Rate limit exceeded. Three
                independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every
                authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only
                tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the
                endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or
                without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max,
                reserved before any item is executed. A batch with N requested items costs N item units, including
                duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max,
                which is the most item work a key can buy through the request limiter at all: a caller may spend their
                plan's entire request minute on full 25-item batches without the item budget being what stops them. The
                REQUEST budget is the effective ceiling, and batching is never the more expensive choice. The item
                budget can still deny at a sliding-window boundary (both counters carry the previous window forward with
                a floor, and the item counter runs 25x the request counter), so honor a 429 from either. Over-quota
                batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset
                before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000
                authenticated requests per UTC calendar month. Over the plan's included requests: with pay as you go on,
                the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the included allowance
                (2,000,000 requests for Pro); without it, from October 1, 2026, the next request answers 429
                rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's reset.
                Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not counted.
                X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of
                next month) are on every response a route answers for a counted request, on the monthly-quota 429, and
                on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other refusal or
                failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP
                message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every
                caller behind one address and counted before authentication, on every route. A 429 from it carries
                error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained
                over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a
                request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error ``error`` is ``McpJsonRpcError |
                ApiError0XinsiderComMcpApi | RawError``."""
        return unwrap(
            self._with_raw_response.create_mcp_json_rpc_response(
                body,
                x_query_validation=x_query_validation,
                mcp_session_id=mcp_session_id,
                mcp_protocol_version=mcp_protocol_version,
                request_options=request_options,
            ),
        )

    def open_mcp_event_stream(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The MCP Streamable HTTP transport lets a client GET the endpoint to open a server-to-client
        text/event-stream, and lets the server answer 405 Method Not Allowed when it offers no such stream. This server
        sends no notifications, so an authenticated GET answers 405 with Allow: POST, a JSON-RPC error body (code
        -32004) and X-Mcp-Error-Code: -32004; a conforming client (the reference @modelcontextprotocol/sdk included)
        reads the 405 as no stream here and does not retry. Without a credential the GET answers 401 with the
        WWW-Authenticate challenge naming /.well-known/oauth-protected-resource/api/v1/mcp, which is where a client that
        has only run the public handshake learns to start the OAuth flow. Until 2026-09-22 an authenticated GET answered
        200 text/event-stream and closed the body at once, which conforming clients reconnected to every second. Every
        JSON-RPC request goes over POST. Since 2026-10-18 the authenticated 405 spends no per-minute request, monthly
        quota or pay-as-you-go usage, and reports the per-IP budget in RateLimit-*.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: No server-to-client stream is offered. Allow: POST names the one method the endpoint serves. Not a
                failure: send JSON-RPC requests with POST. The body is a JSON-RPC error object, not the REST error
                envelope: this answer comes from the MCP transport, while the 401, 403 and 429 above it come from the
                credential and rate-limit layers in front of it. Missing or invalid API key Origin rejected. Rate limit
                exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
                window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint
                /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD
                and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go
                usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on
                Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs N item
                units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 =
                200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a caller
                may spend their plan's entire request minute on full 25-item batches without the item budget being what
                stops them. The REQUEST budget is the effective ceiling, and batching is never the more expensive
                choice. The item budget can still deny at a sliding-window boundary (both counters carry the previous
                window forward with a floor, and the item counter runs 25x the request counter), so honor a 429 from
                either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and
                RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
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
                meta.request_id equal to X-Request-Id. Unexpected server error ``error`` is ``ApiError0XinsiderComMcpApi
                | McpJsonRpcError | RawError``."""
        return unwrap(
            self._with_raw_response.open_mcp_event_stream(
                x_query_validation=x_query_validation,
                mcp_session_id=mcp_session_id,
                mcp_protocol_version=mcp_protocol_version,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> McpWithRawResponse:
        return self._with_raw_response


class AsyncMcp:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMcpWithRawResponse(client, server, auth)

    async def create_mcp_json_rpc_response(
        self,
        body: ApiV1McpRequest | ApiV1McpRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1McpResponse:
        """Model Context Protocol (MCP) Streamable HTTP transport. Accepts one JSON-RPC 2.0 request or notification.
        ID-bearing initialize, ping, tools/list, and tools/call requests receive one same-ID JSON-RPC response. ID-less
        ping, notifications/initialized, and notifications/cancelled receive HTTP 202 with no body; other ID-less
        methods and unsolicited response messages receive HTTP 400 with no body. Unknown cancellation IDs are ignored;
        cancellation does not stop running tool work. Only tools/call is counted against the per-minute request budget,
        the monthly quota and pay-as-you-go usage; every other message, with or without a key, spends none of them and
        reports the per-IP budget in RateLimit-* (since 2026-10-18). Remote MCP exposes 55 read-only tools for public V1
        read operations: get_leaderboard, get_trader, batch_get_traders, get_large_trades, get_large_trade,
        get_large_trades_history, get_whale_trades, get_whale_trade, get_whale_trades_history, get_edge_hunter,
        list_games, get_game, get_market_flow, batch_get_market_flow, get_market_intel, batch_get_market_intel,
        get_sharp_money_flows, get_smart_money_flows, get_market_snapshot, get_suspicious_trades, get_suspicious_trade,
        get_insider_radar, get_insider_radar_flag, get_positions, get_position_timeline, get_position_timeline_by_id,
        search_markets, search_content, explore_markets, get_event_replay_since, list_webhooks, get_webhook,
        get_daily_report_snapshot, get_weekly_report_snapshot, get_monthly_report_snapshot, get_report,
        get_trader_export_snapshot, get_coverage, get_platforms, get_large_positions, get_trending_wallets,
        get_trader_pnl, get_pick_of_the_day, get_pick_of_the_day_ledger_entry, get_pick_of_the_day_archive,
        get_trader_context, get_trader_categories, get_trader_grade_at, get_market_holders, get_market_candles,
        get_combo_fills, get_combos_summary, get_combo, get_large_trade_counterparty_executions,
        get_large_trade_counterparty_makers. Webhook create/update/delete/verify/rotate operations are intentionally not
        exposed as remote MCP tools. The remote endpoint advertises tools only; it does not implement resources/list,
        resources/read, prompts/list, or prompts/get. Each tool dispatches to the matching /api/v1/* handler in-process
        so auth, rate limits, and payload shape match. initialize, notifications/initialized, ping and tools/list answer
        without a credential; tools/call (and any GET) need Authorization: Bearer with an OAuth 2.1 access token (see
        the oauth2 security scheme; a tool outside the token's scopes returns isError) or an API key, and without one
        answer HTTP 401 with a WWW-Authenticate challenge whose resource_metadata names the RFC 9728 document at
        /.well-known/oauth-protected-resource/api/v1/mcp. A key in a ?token= query parameter is rejected on every
        authenticated route (the public routes ignore it) with 401 invalid_api_key and error.reason api_key_in_query,
        because URLs land in shell history, browser history, and logs; a client that can only take a URL can run the
        @0xinsider/mcp stdio package. Mcp-Session-Id is minted on initialize and echoed on every response. Origin
        header, when present, is validated against the 0xinsider + localhost allowlist. tools/call arguments are
        validated against the tool's advertised inputSchema before anything runs: a non-object, an unknown key, a wrong
        type, an out-of-range number, a value outside an enum or an argument combination outside a oneOf answers a tool
        result with isError true whose text names the field, never a query built from the arguments that fit.

        Args:
            body: MCP JSON-RPC 2.0 request or notification envelope. Omit id for supported notifications.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize; echoed on every subsequent request.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            JSON-RPC response

        Raises:
            ApiError: JSON-RPC parse or invalid-request error. Unsupported ID-less methods and unsolicited responses
                have no body. Missing or invalid API key Active Pro subscription required. The key is valid but the
                account has no active Pro subscription; error.reason is subscription_inactive and error.message names
                the reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no
                Retry-After, never retry on a schedule. Origin rejected or tier forbidden. Rate limit exceeded. Three
                independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on every
                authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only
                tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the
                endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with or
                without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max,
                reserved before any item is executed. A batch with N requested items costs N item units, including
                duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max,
                which is the most item work a key can buy through the request limiter at all: a caller may spend their
                plan's entire request minute on full 25-item batches without the item budget being what stops them. The
                REQUEST budget is the effective ceiling, and batching is never the more expensive choice. The item
                budget can still deny at a sliding-window boundary (both counters carry the previous window forward with
                a floor, and the item counter runs 25x the request counter), so honor a 429 from either. Over-quota
                batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and RateLimit-Reset
                before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max includes 2,000,000
                authenticated requests per UTC calendar month. Over the plan's included requests: with pay as you go on,
                the excess bills at USD 0.20 per 1,000 on a monthly invoice, up to four times the included allowance
                (2,000,000 requests for Pro); without it, from October 1, 2026, the next request answers 429
                rate_limited with error.reason monthly_quota_exceeded and a Retry-After to the month's reset.
                Pay-as-you-go accounts receive the same refusal at their ceiling. A refused request is not counted.
                X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining, and X-Monthly-Quota-Reset (unix seconds, the first of
                next month) are on every response a route answers for a counted request, on the monthly-quota 429, and
                on GET /api/v1/me and GET /api/v1/usage, which read the month without spending it. Any other refusal or
                failure before the route runs, such as a per-minute 429 or a 401, carries none, nor does a remote MCP
                message other than tools/call. (4) The per-address budget: 1200 requests/minute per IP, shared by every
                caller behind one address and counted before authentication, on every route. A 429 from it carries
                error.reason ip_rate_limited and describes that bucket in RateLimit-*; a throttled address (sustained
                over-limit traffic) carries error.reason ip_throttled with a Retry-After of minutes to days, and a
                request before it does not shorten the cooldown. Every 429 is the standard error envelope with
                meta.request_id equal to X-Request-Id. Unexpected server error ``error`` is ``McpJsonRpcError |
                ApiError0XinsiderComMcpApi | RawError``."""
        return unwrap(
            await self._with_raw_response.create_mcp_json_rpc_response(
                body,
                x_query_validation=x_query_validation,
                mcp_session_id=mcp_session_id,
                mcp_protocol_version=mcp_protocol_version,
                request_options=request_options,
            ),
        )

    async def open_mcp_event_stream(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The MCP Streamable HTTP transport lets a client GET the endpoint to open a server-to-client
        text/event-stream, and lets the server answer 405 Method Not Allowed when it offers no such stream. This server
        sends no notifications, so an authenticated GET answers 405 with Allow: POST, a JSON-RPC error body (code
        -32004) and X-Mcp-Error-Code: -32004; a conforming client (the reference @modelcontextprotocol/sdk included)
        reads the 405 as no stream here and does not retry. Without a credential the GET answers 401 with the
        WWW-Authenticate challenge naming /.well-known/oauth-protected-resource/api/v1/mcp, which is where a client that
        has only run the public handshake learns to start the OAuth flow. Until 2026-09-22 an authenticated GET answered
        200 text/event-stream and closed the body at once, which conforming clients reconnected to every second. Every
        JSON-RPC request goes over POST. Since 2026-10-18 the authenticated 405 spends no per-minute request, monthly
        quota or pay-as-you-go usage, and reports the per-IP budget in RateLimit-*.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: No server-to-client stream is offered. Allow: POST names the one method the endpoint serves. Not a
                failure: send JSON-RPC requests with POST. The body is a JSON-RPC error object, not the REST error
                envelope: this answer comes from the MCP transport, while the 401, 403 and 429 above it come from the
                credential and rate-limit layers in front of it. Missing or invalid API key Origin rejected. Rate limit
                exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
                window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint
                /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD
                and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go
                usage, with or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on
                Pro, 5000 on Max, reserved before any item is executed. A batch with N requested items costs N item
                units, including duplicate and invalid items. 2500 = 100 requests x 25 items per batch on Pro, 5000 =
                200 x 25 on Max, which is the most item work a key can buy through the request limiter at all: a caller
                may spend their plan's entire request minute on full 25-item batches without the item budget being what
                stops them. The REQUEST budget is the effective ceiling, and batching is never the more expensive
                choice. The item budget can still deny at a sliding-window boundary (both counters carry the previous
                window forward with a floor, and the item counter runs 25x the request counter), so honor a 429 from
                either. Over-quota batches return 429 with Retry-After plus RateLimit-Limit, RateLimit-Remaining, and
                RateLimit-Reset before any item work is done. (3) The monthly quota: Pro includes 500,000 and Max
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
                meta.request_id equal to X-Request-Id. Unexpected server error ``error`` is ``ApiError0XinsiderComMcpApi
                | McpJsonRpcError | RawError``."""
        return unwrap(
            await self._with_raw_response.open_mcp_event_stream(
                x_query_validation=x_query_validation,
                mcp_session_id=mcp_session_id,
                mcp_protocol_version=mcp_protocol_version,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMcpWithRawResponse:
        return self._with_raw_response


class McpWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_mcp_json_rpc_response(
        self,
        body: ApiV1McpRequest | ApiV1McpRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1McpResponse, CreateMcpJsonRpcResponseErrorBody]:
        """Model Context Protocol (MCP) Streamable HTTP transport. Accepts one JSON-RPC 2.0 request or notification.
        ID-bearing initialize, ping, tools/list, and tools/call requests receive one same-ID JSON-RPC response. ID-less
        ping, notifications/initialized, and notifications/cancelled receive HTTP 202 with no body; other ID-less
        methods and unsolicited response messages receive HTTP 400 with no body. Unknown cancellation IDs are ignored;
        cancellation does not stop running tool work. Only tools/call is counted against the per-minute request budget,
        the monthly quota and pay-as-you-go usage; every other message, with or without a key, spends none of them and
        reports the per-IP budget in RateLimit-* (since 2026-10-18). Remote MCP exposes 55 read-only tools for public V1
        read operations: get_leaderboard, get_trader, batch_get_traders, get_large_trades, get_large_trade,
        get_large_trades_history, get_whale_trades, get_whale_trade, get_whale_trades_history, get_edge_hunter,
        list_games, get_game, get_market_flow, batch_get_market_flow, get_market_intel, batch_get_market_intel,
        get_sharp_money_flows, get_smart_money_flows, get_market_snapshot, get_suspicious_trades, get_suspicious_trade,
        get_insider_radar, get_insider_radar_flag, get_positions, get_position_timeline, get_position_timeline_by_id,
        search_markets, search_content, explore_markets, get_event_replay_since, list_webhooks, get_webhook,
        get_daily_report_snapshot, get_weekly_report_snapshot, get_monthly_report_snapshot, get_report,
        get_trader_export_snapshot, get_coverage, get_platforms, get_large_positions, get_trending_wallets,
        get_trader_pnl, get_pick_of_the_day, get_pick_of_the_day_ledger_entry, get_pick_of_the_day_archive,
        get_trader_context, get_trader_categories, get_trader_grade_at, get_market_holders, get_market_candles,
        get_combo_fills, get_combos_summary, get_combo, get_large_trade_counterparty_executions,
        get_large_trade_counterparty_makers. Webhook create/update/delete/verify/rotate operations are intentionally not
        exposed as remote MCP tools. The remote endpoint advertises tools only; it does not implement resources/list,
        resources/read, prompts/list, or prompts/get. Each tool dispatches to the matching /api/v1/* handler in-process
        so auth, rate limits, and payload shape match. initialize, notifications/initialized, ping and tools/list answer
        without a credential; tools/call (and any GET) need Authorization: Bearer with an OAuth 2.1 access token (see
        the oauth2 security scheme; a tool outside the token's scopes returns isError) or an API key, and without one
        answer HTTP 401 with a WWW-Authenticate challenge whose resource_metadata names the RFC 9728 document at
        /.well-known/oauth-protected-resource/api/v1/mcp. A key in a ?token= query parameter is rejected on every
        authenticated route (the public routes ignore it) with 401 invalid_api_key and error.reason api_key_in_query,
        because URLs land in shell history, browser history, and logs; a client that can only take a URL can run the
        @0xinsider/mcp stdio package. Mcp-Session-Id is minted on initialize and echoed on every response. Origin
        header, when present, is validated against the 0xinsider + localhost allowlist. tools/call arguments are
        validated against the tool's advertised inputSchema before anything runs: a non-object, an unknown key, a wrong
        type, an out-of-range number, a value outside an enum or an argument combination outside a oneOf answers a tool
        result with isError true whose text names the field, never a query built from the arguments that fit.

        Args:
            body: MCP JSON-RPC 2.0 request or notification envelope. Omit id for supported notifications.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize; echoed on every subsequent request.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/mcp"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Mcp-Session-Id", mcp_session_id),
                param[McpProtocolVersionOrStr | None]("MCP-Protocol-Version", mcp_protocol_version),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1McpRequest | ApiV1McpRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1McpResponse],
            error_mapper=create_mcp_json_rpc_response_error_mapper,
            request_options=request_options,
        )

    def open_mcp_event_stream(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OpenMcpEventStreamErrorBody]:
        """The MCP Streamable HTTP transport lets a client GET the endpoint to open a server-to-client
        text/event-stream, and lets the server answer 405 Method Not Allowed when it offers no such stream. This server
        sends no notifications, so an authenticated GET answers 405 with Allow: POST, a JSON-RPC error body (code
        -32004) and X-Mcp-Error-Code: -32004; a conforming client (the reference @modelcontextprotocol/sdk included)
        reads the 405 as no stream here and does not retry. Without a credential the GET answers 401 with the
        WWW-Authenticate challenge naming /.well-known/oauth-protected-resource/api/v1/mcp, which is where a client that
        has only run the public handshake learns to start the OAuth flow. Until 2026-09-22 an authenticated GET answered
        200 text/event-stream and closed the body at once, which conforming clients reconnected to every second. Every
        JSON-RPC request goes over POST. Since 2026-10-18 the authenticated 405 spends no per-minute request, monthly
        quota or pay-as-you-go usage, and reports the per-IP budget in RateLimit-*.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/mcp"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Mcp-Session-Id", mcp_session_id),
                param[McpProtocolVersionOrStr | None]("MCP-Protocol-Version", mcp_protocol_version),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=open_mcp_event_stream_error_mapper,
            request_options=request_options,
        )


class AsyncMcpWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_mcp_json_rpc_response(
        self,
        body: ApiV1McpRequest | ApiV1McpRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1McpResponse, CreateMcpJsonRpcResponseErrorBody]:
        """Model Context Protocol (MCP) Streamable HTTP transport. Accepts one JSON-RPC 2.0 request or notification.
        ID-bearing initialize, ping, tools/list, and tools/call requests receive one same-ID JSON-RPC response. ID-less
        ping, notifications/initialized, and notifications/cancelled receive HTTP 202 with no body; other ID-less
        methods and unsolicited response messages receive HTTP 400 with no body. Unknown cancellation IDs are ignored;
        cancellation does not stop running tool work. Only tools/call is counted against the per-minute request budget,
        the monthly quota and pay-as-you-go usage; every other message, with or without a key, spends none of them and
        reports the per-IP budget in RateLimit-* (since 2026-10-18). Remote MCP exposes 55 read-only tools for public V1
        read operations: get_leaderboard, get_trader, batch_get_traders, get_large_trades, get_large_trade,
        get_large_trades_history, get_whale_trades, get_whale_trade, get_whale_trades_history, get_edge_hunter,
        list_games, get_game, get_market_flow, batch_get_market_flow, get_market_intel, batch_get_market_intel,
        get_sharp_money_flows, get_smart_money_flows, get_market_snapshot, get_suspicious_trades, get_suspicious_trade,
        get_insider_radar, get_insider_radar_flag, get_positions, get_position_timeline, get_position_timeline_by_id,
        search_markets, search_content, explore_markets, get_event_replay_since, list_webhooks, get_webhook,
        get_daily_report_snapshot, get_weekly_report_snapshot, get_monthly_report_snapshot, get_report,
        get_trader_export_snapshot, get_coverage, get_platforms, get_large_positions, get_trending_wallets,
        get_trader_pnl, get_pick_of_the_day, get_pick_of_the_day_ledger_entry, get_pick_of_the_day_archive,
        get_trader_context, get_trader_categories, get_trader_grade_at, get_market_holders, get_market_candles,
        get_combo_fills, get_combos_summary, get_combo, get_large_trade_counterparty_executions,
        get_large_trade_counterparty_makers. Webhook create/update/delete/verify/rotate operations are intentionally not
        exposed as remote MCP tools. The remote endpoint advertises tools only; it does not implement resources/list,
        resources/read, prompts/list, or prompts/get. Each tool dispatches to the matching /api/v1/* handler in-process
        so auth, rate limits, and payload shape match. initialize, notifications/initialized, ping and tools/list answer
        without a credential; tools/call (and any GET) need Authorization: Bearer with an OAuth 2.1 access token (see
        the oauth2 security scheme; a tool outside the token's scopes returns isError) or an API key, and without one
        answer HTTP 401 with a WWW-Authenticate challenge whose resource_metadata names the RFC 9728 document at
        /.well-known/oauth-protected-resource/api/v1/mcp. A key in a ?token= query parameter is rejected on every
        authenticated route (the public routes ignore it) with 401 invalid_api_key and error.reason api_key_in_query,
        because URLs land in shell history, browser history, and logs; a client that can only take a URL can run the
        @0xinsider/mcp stdio package. Mcp-Session-Id is minted on initialize and echoed on every response. Origin
        header, when present, is validated against the 0xinsider + localhost allowlist. tools/call arguments are
        validated against the tool's advertised inputSchema before anything runs: a non-object, an unknown key, a wrong
        type, an out-of-range number, a value outside an enum or an argument combination outside a oneOf answers a tool
        result with isError true whose text names the field, never a query built from the arguments that fit.

        Args:
            body: MCP JSON-RPC 2.0 request or notification envelope. Omit id for supported notifications.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize; echoed on every subsequent request.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/mcp"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Mcp-Session-Id", mcp_session_id),
                param[McpProtocolVersionOrStr | None]("MCP-Protocol-Version", mcp_protocol_version),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1McpRequest | ApiV1McpRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1McpResponse],
            error_mapper=create_mcp_json_rpc_response_error_mapper,
            request_options=request_options,
        )

    async def open_mcp_event_stream(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        mcp_session_id: str | None = None,
        mcp_protocol_version: McpProtocolVersionOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OpenMcpEventStreamErrorBody]:
        """The MCP Streamable HTTP transport lets a client GET the endpoint to open a server-to-client
        text/event-stream, and lets the server answer 405 Method Not Allowed when it offers no such stream. This server
        sends no notifications, so an authenticated GET answers 405 with Allow: POST, a JSON-RPC error body (code
        -32004) and X-Mcp-Error-Code: -32004; a conforming client (the reference @modelcontextprotocol/sdk included)
        reads the 405 as no stream here and does not retry. Without a credential the GET answers 401 with the
        WWW-Authenticate challenge naming /.well-known/oauth-protected-resource/api/v1/mcp, which is where a client that
        has only run the public handshake learns to start the OAuth flow. Until 2026-09-22 an authenticated GET answered
        200 text/event-stream and closed the body at once, which conforming clients reconnected to every second. Every
        JSON-RPC request goes over POST. Since 2026-10-18 the authenticated 405 spends no per-minute request, monthly
        quota or pay-as-you-go usage, and reports the per-IP budget in RateLimit-*.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            mcp_session_id: Session ID minted by the server on initialize.
            mcp_protocol_version: The negotiated MCP protocol revision, sent on every request after initialize (MCP
                Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other
                value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/mcp"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Mcp-Session-Id", mcp_session_id),
                param[McpProtocolVersionOrStr | None]("MCP-Protocol-Version", mcp_protocol_version),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=open_mcp_event_stream_error_mapper,
            request_options=request_options,
        )
