from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncEventStream,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    EventStream,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_text_event_decoder,
    param,
    text_event_decoder,
    unwrap,
)
from ..errors.get_stream_error import GetStreamErrorBody, get_stream_error_mapper
from ..models.enums.min_grade import MinGradeOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Streaming:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamingWithRawResponse(client, server, auth)

    def get_stream(
        self,
        *,
        last_event_id_query: str | None = None,
        seq: str | None = None,
        event: str | None = None,
        condition_id: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        wallet: str | None = None,
        min_size: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        last_event_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> EventStream[str]:
        """Server-Sent Events stream of the live feed envelopes the platform already broadcasts (whale-trade pulses and
        other public/Pro feed events). Forwards the same backend-owned envelope shape as the internal feed; no provider
        data is recomputed. LiveScoreChanged frames may include optional live_score.tennis_points from API-Tennis in
        scoreboard order. This group has independent source_revision, observed_at, expires_at, set_number, and games;
        serving_side is omitted when unknown. Discard the group at expiry or set/game mismatch, and never compare its
        revision with the enclosing Polymarket score revision. Use event=LiveScoreChanged without market, wallet, grade,
        or size filters to receive these frames, which carry event_slug rather than condition_id. Authenticated via the
        oxi_sk Bearer key like every other /api/v1 endpoint, and limited to a small number of concurrent connections per
        API key and a cluster-wide ceiling across all keys (HTTP 429 with Retry-After when either cap is exceeded; HTTP
        503 with Retry-After if a required Redis service is briefly unavailable). Each delivered frame carries an SSE id
        from one cluster-shared sequence that remains valid across backend replicas and process restarts. Reconnect with
        the Last-Event-ID header (or the last_event_id / seq query fallback) to replay the missed window before resuming
        live. When the requested resume point is older than the retained window, ahead of the current sequence,
        separated from live delivery by an uncovered gap, or the server's sequence counter restarts mid-stream (a
        completeness.status of truncated, lagged, or reset), the stream emits a resync marker event (event: resync)
        instead of silently skipping frames. Idle connections receive periodic ': keep-alive' comment lines. This is a
        long-lived response: keep the connection open and read frames as they arrive. Authorization is re-checked for as
        long as the stream is open: checks become due every 30 seconds and the credential cache has a 10-second TTL.
        Body polling and lookup I/O can delay terminal delivery. A key that is revoked, expired or rotated, or an
        account that is deleted, locked or no longer subscribed, ends the stream with one terminal 'event: error' frame
        and then closes the connection. The frame's JSON is { type: 'error', error: , retry: }; retry is false for every
        credential and account refusal (a reconnect is refused with the same 401, 402, 403 or 423), and true only when
        the credential store stopped answering (code rate_limit_unavailable with reason database_unavailable when
        protected-delivery grace expires 90 seconds after the last confirmed check; terminal arrival depends on body
        polling), in which case reconnect after the error's retry_at with Last-Event-ID set to the frame's id to resume.
        Replay uses the same ongoing authorization as live delivery. When a paused response resumes, due authorization
        and terminal controls run before another protected replay frame is emitted; bytes already handed to HTTP cannot
        be recalled. A healthy response paused beyond the grace period must complete one fresh check before protected
        delivery resumes. Compatible unexpired tennis_points survives temporary supplemental snapshot unavailability or
        contention; expiry and set/game mismatch still clear it.

        Args:
            last_event_id_query: Query-string fallback for the Last-Event-ID resume cursor when the client cannot set
                the request header. Numeric cluster-shared sequence id; non-numeric or absent attaches live with no
                replay. A future or expired id emits resync.
            seq: Alias for last_event_id. Numeric cluster-shared sequence id to resume after; non-numeric or absent
                attaches live with no replay. A future or expired id emits resync.
            event: Optional per-connection subscribe-time filter. Comma-separated list of frame wire types (the SSE
                'type' discriminator, e.g. WhaleTradesInserted,wallet_grade_changed); a frame passes only when its type
                is in the set. An unknown token returns HTTP 400 naming the offending value. An empty/all-whitespace
                value is treated as absent (no constraint). Applied to BOTH the replay window and live frames, and
                always AFTER the per-subscriber privacy gate, so it can never widen visibility beyond what the key may
                already see. Combines with condition_id and min_grade as a logical AND; an absent param adds no
                constraint.
            condition_id: Optional per-connection subscribe-time filter. Raw provider condition_id or mkt_-prefixed
                market id (normalized the same way the other v1 market endpoints normalize). A frame passes only when it
                carries a matching condition_id field; frames that carry no condition_id (e.g. whale-pulse events) are
                EXCLUDED while this is set. An empty value after normalization returns HTTP 400. Combines with event and
                min_grade as a logical AND; an absent param adds no constraint.
            min_grade: Optional per-connection subscribe-time filter. A frame passes only when it carries a grade field
                whose grade is better-or-equal to this minimum (S is best). Frames without a grade (every frame except
                wallet_grade_changed and LargeTradeInsertedV2) are excluded. An invalid grade returns HTTP 400. Combines
                with the other filters as a logical AND.
            wallet: Filter LargeTradeInsertedV2 frames to this Polymarket wallet. Other event types have no wallet and
                are excluded when set. Applied to live and retained Redis frames after privacy checks.
            min_size: Filter LargeTradeInsertedV2 frames to trades at or above this USD notional. Positive decimal with
                at most six places; other event types are excluded when set.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            last_event_id: Cluster-shared sequence id of the last frame the client successfully processed. The stream
                replays the strictly-newer retained window before resuming live, even when reconnect routing changes
                replicas. A future or expired id emits resync. Browser EventSource clients send this automatically on
                reconnect. Omit to attach live from now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open Server-Sent Events stream. The body is an unbounded text/event-stream of frames; each data frame is a
            JSON feed envelope (with cluster-shared seq, published_at, type, and event-specific fields) and carries an
            SSE id equal to seq. resync marker frames use event: resync for expired, future, lagged, sequence-reset, or
            otherwise uncovered cursors. A terminal event: error frame (id: <last observed seq>, data: { type: 'error',
            error: { code, message, ... }, retry: <boolean> }) ends the stream when the key or account it was opened
            with no longer authorizes it, or when the credential store has not confirmed it within 90 seconds; the
            connection closes after it.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Account is locked Rate
                limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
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
                meta.request_id equal to X-Request-Id. Unexpected server error A required Redis-backed admission or
                shared replay service is unavailable; retry after the outage cooldown ``error`` is ``ApiErrorModel |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_stream(
                last_event_id_query=last_event_id_query,
                seq=seq,
                event=event,
                condition_id=condition_id,
                min_grade=min_grade,
                wallet=wallet,
                min_size=min_size,
                x_query_validation=x_query_validation,
                last_event_id=last_event_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StreamingWithRawResponse:
        return self._with_raw_response


class AsyncStreaming:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamingWithRawResponse(client, server, auth)

    async def get_stream(
        self,
        *,
        last_event_id_query: str | None = None,
        seq: str | None = None,
        event: str | None = None,
        condition_id: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        wallet: str | None = None,
        min_size: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        last_event_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AsyncEventStream[str]:
        """Server-Sent Events stream of the live feed envelopes the platform already broadcasts (whale-trade pulses and
        other public/Pro feed events). Forwards the same backend-owned envelope shape as the internal feed; no provider
        data is recomputed. LiveScoreChanged frames may include optional live_score.tennis_points from API-Tennis in
        scoreboard order. This group has independent source_revision, observed_at, expires_at, set_number, and games;
        serving_side is omitted when unknown. Discard the group at expiry or set/game mismatch, and never compare its
        revision with the enclosing Polymarket score revision. Use event=LiveScoreChanged without market, wallet, grade,
        or size filters to receive these frames, which carry event_slug rather than condition_id. Authenticated via the
        oxi_sk Bearer key like every other /api/v1 endpoint, and limited to a small number of concurrent connections per
        API key and a cluster-wide ceiling across all keys (HTTP 429 with Retry-After when either cap is exceeded; HTTP
        503 with Retry-After if a required Redis service is briefly unavailable). Each delivered frame carries an SSE id
        from one cluster-shared sequence that remains valid across backend replicas and process restarts. Reconnect with
        the Last-Event-ID header (or the last_event_id / seq query fallback) to replay the missed window before resuming
        live. When the requested resume point is older than the retained window, ahead of the current sequence,
        separated from live delivery by an uncovered gap, or the server's sequence counter restarts mid-stream (a
        completeness.status of truncated, lagged, or reset), the stream emits a resync marker event (event: resync)
        instead of silently skipping frames. Idle connections receive periodic ': keep-alive' comment lines. This is a
        long-lived response: keep the connection open and read frames as they arrive. Authorization is re-checked for as
        long as the stream is open: checks become due every 30 seconds and the credential cache has a 10-second TTL.
        Body polling and lookup I/O can delay terminal delivery. A key that is revoked, expired or rotated, or an
        account that is deleted, locked or no longer subscribed, ends the stream with one terminal 'event: error' frame
        and then closes the connection. The frame's JSON is { type: 'error', error: , retry: }; retry is false for every
        credential and account refusal (a reconnect is refused with the same 401, 402, 403 or 423), and true only when
        the credential store stopped answering (code rate_limit_unavailable with reason database_unavailable when
        protected-delivery grace expires 90 seconds after the last confirmed check; terminal arrival depends on body
        polling), in which case reconnect after the error's retry_at with Last-Event-ID set to the frame's id to resume.
        Replay uses the same ongoing authorization as live delivery. When a paused response resumes, due authorization
        and terminal controls run before another protected replay frame is emitted; bytes already handed to HTTP cannot
        be recalled. A healthy response paused beyond the grace period must complete one fresh check before protected
        delivery resumes. Compatible unexpired tennis_points survives temporary supplemental snapshot unavailability or
        contention; expiry and set/game mismatch still clear it.

        Args:
            last_event_id_query: Query-string fallback for the Last-Event-ID resume cursor when the client cannot set
                the request header. Numeric cluster-shared sequence id; non-numeric or absent attaches live with no
                replay. A future or expired id emits resync.
            seq: Alias for last_event_id. Numeric cluster-shared sequence id to resume after; non-numeric or absent
                attaches live with no replay. A future or expired id emits resync.
            event: Optional per-connection subscribe-time filter. Comma-separated list of frame wire types (the SSE
                'type' discriminator, e.g. WhaleTradesInserted,wallet_grade_changed); a frame passes only when its type
                is in the set. An unknown token returns HTTP 400 naming the offending value. An empty/all-whitespace
                value is treated as absent (no constraint). Applied to BOTH the replay window and live frames, and
                always AFTER the per-subscriber privacy gate, so it can never widen visibility beyond what the key may
                already see. Combines with condition_id and min_grade as a logical AND; an absent param adds no
                constraint.
            condition_id: Optional per-connection subscribe-time filter. Raw provider condition_id or mkt_-prefixed
                market id (normalized the same way the other v1 market endpoints normalize). A frame passes only when it
                carries a matching condition_id field; frames that carry no condition_id (e.g. whale-pulse events) are
                EXCLUDED while this is set. An empty value after normalization returns HTTP 400. Combines with event and
                min_grade as a logical AND; an absent param adds no constraint.
            min_grade: Optional per-connection subscribe-time filter. A frame passes only when it carries a grade field
                whose grade is better-or-equal to this minimum (S is best). Frames without a grade (every frame except
                wallet_grade_changed and LargeTradeInsertedV2) are excluded. An invalid grade returns HTTP 400. Combines
                with the other filters as a logical AND.
            wallet: Filter LargeTradeInsertedV2 frames to this Polymarket wallet. Other event types have no wallet and
                are excluded when set. Applied to live and retained Redis frames after privacy checks.
            min_size: Filter LargeTradeInsertedV2 frames to trades at or above this USD notional. Positive decimal with
                at most six places; other event types are excluded when set.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            last_event_id: Cluster-shared sequence id of the last frame the client successfully processed. The stream
                replays the strictly-newer retained window before resuming live, even when reconnect routing changes
                replicas. A future or expired id emits resync. Browser EventSource clients send this automatically on
                reconnect. Omit to attach live from now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open Server-Sent Events stream. The body is an unbounded text/event-stream of frames; each data frame is a
            JSON feed envelope (with cluster-shared seq, published_at, type, and event-specific fields) and carries an
            SSE id equal to seq. resync marker frames use event: resync for expired, future, lagged, sequence-reset, or
            otherwise uncovered cursors. A terminal event: error frame (id: <last observed seq>, data: { type: 'error',
            error: { code, message, ... }, retry: <boolean> }) ends the stream when the key or account it was opened
            with no longer authorizes it, or when the credential store has not confirmed it within 90 seconds; the
            connection closes after it.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Account is locked Rate
                limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding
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
                meta.request_id equal to X-Request-Id. Unexpected server error A required Redis-backed admission or
                shared replay service is unavailable; retry after the outage cooldown ``error`` is ``ApiErrorModel |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_stream(
                last_event_id_query=last_event_id_query,
                seq=seq,
                event=event,
                condition_id=condition_id,
                min_grade=min_grade,
                wallet=wallet,
                min_size=min_size,
                x_query_validation=x_query_validation,
                last_event_id=last_event_id,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStreamingWithRawResponse:
        return self._with_raw_response


class StreamingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_stream(
        self,
        *,
        last_event_id_query: str | None = None,
        seq: str | None = None,
        event: str | None = None,
        condition_id: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        wallet: str | None = None,
        min_size: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        last_event_id: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[EventStream[str], GetStreamErrorBody]:
        """Server-Sent Events stream of the live feed envelopes the platform already broadcasts (whale-trade pulses and
        other public/Pro feed events). Forwards the same backend-owned envelope shape as the internal feed; no provider
        data is recomputed. LiveScoreChanged frames may include optional live_score.tennis_points from API-Tennis in
        scoreboard order. This group has independent source_revision, observed_at, expires_at, set_number, and games;
        serving_side is omitted when unknown. Discard the group at expiry or set/game mismatch, and never compare its
        revision with the enclosing Polymarket score revision. Use event=LiveScoreChanged without market, wallet, grade,
        or size filters to receive these frames, which carry event_slug rather than condition_id. Authenticated via the
        oxi_sk Bearer key like every other /api/v1 endpoint, and limited to a small number of concurrent connections per
        API key and a cluster-wide ceiling across all keys (HTTP 429 with Retry-After when either cap is exceeded; HTTP
        503 with Retry-After if a required Redis service is briefly unavailable). Each delivered frame carries an SSE id
        from one cluster-shared sequence that remains valid across backend replicas and process restarts. Reconnect with
        the Last-Event-ID header (or the last_event_id / seq query fallback) to replay the missed window before resuming
        live. When the requested resume point is older than the retained window, ahead of the current sequence,
        separated from live delivery by an uncovered gap, or the server's sequence counter restarts mid-stream (a
        completeness.status of truncated, lagged, or reset), the stream emits a resync marker event (event: resync)
        instead of silently skipping frames. Idle connections receive periodic ': keep-alive' comment lines. This is a
        long-lived response: keep the connection open and read frames as they arrive. Authorization is re-checked for as
        long as the stream is open: checks become due every 30 seconds and the credential cache has a 10-second TTL.
        Body polling and lookup I/O can delay terminal delivery. A key that is revoked, expired or rotated, or an
        account that is deleted, locked or no longer subscribed, ends the stream with one terminal 'event: error' frame
        and then closes the connection. The frame's JSON is { type: 'error', error: , retry: }; retry is false for every
        credential and account refusal (a reconnect is refused with the same 401, 402, 403 or 423), and true only when
        the credential store stopped answering (code rate_limit_unavailable with reason database_unavailable when
        protected-delivery grace expires 90 seconds after the last confirmed check; terminal arrival depends on body
        polling), in which case reconnect after the error's retry_at with Last-Event-ID set to the frame's id to resume.
        Replay uses the same ongoing authorization as live delivery. When a paused response resumes, due authorization
        and terminal controls run before another protected replay frame is emitted; bytes already handed to HTTP cannot
        be recalled. A healthy response paused beyond the grace period must complete one fresh check before protected
        delivery resumes. Compatible unexpired tennis_points survives temporary supplemental snapshot unavailability or
        contention; expiry and set/game mismatch still clear it.

        Args:
            last_event_id_query: Query-string fallback for the Last-Event-ID resume cursor when the client cannot set
                the request header. Numeric cluster-shared sequence id; non-numeric or absent attaches live with no
                replay. A future or expired id emits resync.
            seq: Alias for last_event_id. Numeric cluster-shared sequence id to resume after; non-numeric or absent
                attaches live with no replay. A future or expired id emits resync.
            event: Optional per-connection subscribe-time filter. Comma-separated list of frame wire types (the SSE
                'type' discriminator, e.g. WhaleTradesInserted,wallet_grade_changed); a frame passes only when its type
                is in the set. An unknown token returns HTTP 400 naming the offending value. An empty/all-whitespace
                value is treated as absent (no constraint). Applied to BOTH the replay window and live frames, and
                always AFTER the per-subscriber privacy gate, so it can never widen visibility beyond what the key may
                already see. Combines with condition_id and min_grade as a logical AND; an absent param adds no
                constraint.
            condition_id: Optional per-connection subscribe-time filter. Raw provider condition_id or mkt_-prefixed
                market id (normalized the same way the other v1 market endpoints normalize). A frame passes only when it
                carries a matching condition_id field; frames that carry no condition_id (e.g. whale-pulse events) are
                EXCLUDED while this is set. An empty value after normalization returns HTTP 400. Combines with event and
                min_grade as a logical AND; an absent param adds no constraint.
            min_grade: Optional per-connection subscribe-time filter. A frame passes only when it carries a grade field
                whose grade is better-or-equal to this minimum (S is best). Frames without a grade (every frame except
                wallet_grade_changed and LargeTradeInsertedV2) are excluded. An invalid grade returns HTTP 400. Combines
                with the other filters as a logical AND.
            wallet: Filter LargeTradeInsertedV2 frames to this Polymarket wallet. Other event types have no wallet and
                are excluded when set. Applied to live and retained Redis frames after privacy checks.
            min_size: Filter LargeTradeInsertedV2 frames to trades at or above this USD notional. Positive decimal with
                at most six places; other event types are excluded when set.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            last_event_id: Cluster-shared sequence id of the last frame the client successfully processed. The stream
                replays the strictly-newer retained window before resuming live, even when reconnect routing changes
                replicas. A future or expired id emits resync. Browser EventSource clients send this automatically on
                reconnect. Omit to attach live from now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the body unread or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/stream"),
            query_params=[
                param[str | None]("last_event_id", last_event_id_query),
                param[str | None]("seq", seq),
                param[str | None]("event", event),
                param[str | None]("condition_id", condition_id),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[str | None]("wallet", wallet),
                param[str | None]("min_size", min_size),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Last-Event-ID", last_event_id),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=text_event_decoder[str](),
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )


class AsyncStreamingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_stream(
        self,
        *,
        last_event_id_query: str | None = None,
        seq: str | None = None,
        event: str | None = None,
        condition_id: str | None = None,
        min_grade: MinGradeOrStr | None = None,
        wallet: str | None = None,
        min_size: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        last_event_id: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AsyncEventStream[str], GetStreamErrorBody]:
        """Server-Sent Events stream of the live feed envelopes the platform already broadcasts (whale-trade pulses and
        other public/Pro feed events). Forwards the same backend-owned envelope shape as the internal feed; no provider
        data is recomputed. LiveScoreChanged frames may include optional live_score.tennis_points from API-Tennis in
        scoreboard order. This group has independent source_revision, observed_at, expires_at, set_number, and games;
        serving_side is omitted when unknown. Discard the group at expiry or set/game mismatch, and never compare its
        revision with the enclosing Polymarket score revision. Use event=LiveScoreChanged without market, wallet, grade,
        or size filters to receive these frames, which carry event_slug rather than condition_id. Authenticated via the
        oxi_sk Bearer key like every other /api/v1 endpoint, and limited to a small number of concurrent connections per
        API key and a cluster-wide ceiling across all keys (HTTP 429 with Retry-After when either cap is exceeded; HTTP
        503 with Retry-After if a required Redis service is briefly unavailable). Each delivered frame carries an SSE id
        from one cluster-shared sequence that remains valid across backend replicas and process restarts. Reconnect with
        the Last-Event-ID header (or the last_event_id / seq query fallback) to replay the missed window before resuming
        live. When the requested resume point is older than the retained window, ahead of the current sequence,
        separated from live delivery by an uncovered gap, or the server's sequence counter restarts mid-stream (a
        completeness.status of truncated, lagged, or reset), the stream emits a resync marker event (event: resync)
        instead of silently skipping frames. Idle connections receive periodic ': keep-alive' comment lines. This is a
        long-lived response: keep the connection open and read frames as they arrive. Authorization is re-checked for as
        long as the stream is open: checks become due every 30 seconds and the credential cache has a 10-second TTL.
        Body polling and lookup I/O can delay terminal delivery. A key that is revoked, expired or rotated, or an
        account that is deleted, locked or no longer subscribed, ends the stream with one terminal 'event: error' frame
        and then closes the connection. The frame's JSON is { type: 'error', error: , retry: }; retry is false for every
        credential and account refusal (a reconnect is refused with the same 401, 402, 403 or 423), and true only when
        the credential store stopped answering (code rate_limit_unavailable with reason database_unavailable when
        protected-delivery grace expires 90 seconds after the last confirmed check; terminal arrival depends on body
        polling), in which case reconnect after the error's retry_at with Last-Event-ID set to the frame's id to resume.
        Replay uses the same ongoing authorization as live delivery. When a paused response resumes, due authorization
        and terminal controls run before another protected replay frame is emitted; bytes already handed to HTTP cannot
        be recalled. A healthy response paused beyond the grace period must complete one fresh check before protected
        delivery resumes. Compatible unexpired tennis_points survives temporary supplemental snapshot unavailability or
        contention; expiry and set/game mismatch still clear it.

        Args:
            last_event_id_query: Query-string fallback for the Last-Event-ID resume cursor when the client cannot set
                the request header. Numeric cluster-shared sequence id; non-numeric or absent attaches live with no
                replay. A future or expired id emits resync.
            seq: Alias for last_event_id. Numeric cluster-shared sequence id to resume after; non-numeric or absent
                attaches live with no replay. A future or expired id emits resync.
            event: Optional per-connection subscribe-time filter. Comma-separated list of frame wire types (the SSE
                'type' discriminator, e.g. WhaleTradesInserted,wallet_grade_changed); a frame passes only when its type
                is in the set. An unknown token returns HTTP 400 naming the offending value. An empty/all-whitespace
                value is treated as absent (no constraint). Applied to BOTH the replay window and live frames, and
                always AFTER the per-subscriber privacy gate, so it can never widen visibility beyond what the key may
                already see. Combines with condition_id and min_grade as a logical AND; an absent param adds no
                constraint.
            condition_id: Optional per-connection subscribe-time filter. Raw provider condition_id or mkt_-prefixed
                market id (normalized the same way the other v1 market endpoints normalize). A frame passes only when it
                carries a matching condition_id field; frames that carry no condition_id (e.g. whale-pulse events) are
                EXCLUDED while this is set. An empty value after normalization returns HTTP 400. Combines with event and
                min_grade as a logical AND; an absent param adds no constraint.
            min_grade: Optional per-connection subscribe-time filter. A frame passes only when it carries a grade field
                whose grade is better-or-equal to this minimum (S is best). Frames without a grade (every frame except
                wallet_grade_changed and LargeTradeInsertedV2) are excluded. An invalid grade returns HTTP 400. Combines
                with the other filters as a logical AND.
            wallet: Filter LargeTradeInsertedV2 frames to this Polymarket wallet. Other event types have no wallet and
                are excluded when set. Applied to live and retained Redis frames after privacy checks.
            min_size: Filter LargeTradeInsertedV2 frames to trades at or above this USD notional. Positive decimal with
                at most six places; other event types are excluded when set.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            last_event_id: Cluster-shared sequence id of the last frame the client successfully processed. The stream
                replays the strictly-newer retained window before resuming live, even when reconnect routing changes
                replicas. A future or expired id emits resync. Browser EventSource clients send this automatically on
                reconnect. Omit to attach live from now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the body unread or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/stream"),
            query_params=[
                param[str | None]("last_event_id", last_event_id_query),
                param[str | None]("seq", seq),
                param[str | None]("event", event),
                param[str | None]("condition_id", condition_id),
                param[MinGradeOrStr | None]("min_grade", min_grade),
                param[str | None]("wallet", wallet),
                param[str | None]("min_size", min_size),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Last-Event-ID", last_event_id),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_text_event_decoder[str](),
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )
