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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.activate_webhook_secret_error import ActivateWebhookSecretErrorBody, activate_webhook_secret_error_mapper
from ..errors.create_webhook_error import CreateWebhookErrorBody, create_webhook_error_mapper
from ..errors.create_webhook_verification_attempt_error import (
    CreateWebhookVerificationAttemptErrorBody,
    create_webhook_verification_attempt_error_mapper,
)
from ..errors.delete_webhook_error import DeleteWebhookErrorBody, delete_webhook_error_mapper
from ..errors.get_webhook_error import GetWebhookErrorBody, get_webhook_error_mapper
from ..errors.get_webhook_verification_attempt_error import (
    GetWebhookVerificationAttemptErrorBody,
    get_webhook_verification_attempt_error_mapper,
)
from ..errors.list_webhook_deliveries_error import ListWebhookDeliveriesErrorBody, list_webhook_deliveries_error_mapper
from ..errors.list_webhook_events_error import ListWebhookEventsErrorBody, list_webhook_events_error_mapper
from ..errors.list_webhooks_error import ListWebhooksErrorBody, list_webhooks_error_mapper
from ..errors.prepare_webhook_secret_error import PrepareWebhookSecretErrorBody, prepare_webhook_secret_error_mapper
from ..errors.redeliver_webhook_delivery_error import (
    RedeliverWebhookDeliveryErrorBody,
    redeliver_webhook_delivery_error_mapper,
)
from ..errors.retire_webhook_secret_error import RetireWebhookSecretErrorBody, retire_webhook_secret_error_mapper
from ..errors.rotate_webhook_secret_error import RotateWebhookSecretErrorBody, rotate_webhook_secret_error_mapper
from ..errors.update_webhook_error import UpdateWebhookErrorBody, update_webhook_error_mapper
from ..errors.verify_webhook_error import VerifyWebhookErrorBody, verify_webhook_error_mapper
from ..models.api_v1_webhooks_deliveries_redeliver_response import ApiV1WebhooksDeliveriesRedeliverResponse
from ..models.api_v1_webhooks_deliveries_response import ApiV1WebhooksDeliveriesResponse
from ..models.api_v1_webhooks_events_response import ApiV1WebhooksEventsResponse
from ..models.api_v1_webhooks_response import ApiV1WebhooksResponse
from ..models.api_v1_webhooks_response_without_has_more import ApiV1WebhooksResponseWithoutHasMore
from ..models.api_v1_webhooks_rotate_secret_activate_response import ApiV1WebhooksRotateSecretActivateResponse
from ..models.api_v1_webhooks_rotate_secret_prepare_response import ApiV1WebhooksRotateSecretPrepareResponse
from ..models.api_v1_webhooks_rotate_secret_response import ApiV1WebhooksRotateSecretResponse
from ..models.api_v1_webhooks_rotate_secret_retire_response import ApiV1WebhooksRotateSecretRetireResponse
from ..models.api_v1_webhooks_verification_attempts_response import ApiV1WebhooksVerificationAttemptsResponse
from ..models.api_v1_webhooks_verify_response import ApiV1WebhooksVerifyResponse
from ..models.create_webhook_request import CreateWebhookRequest, CreateWebhookRequestDict
from ..models.create_webhook_verification_attempt_request import (
    CreateWebhookVerificationAttemptRequest,
    CreateWebhookVerificationAttemptRequestDict,
)
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..models.update_webhook_request import UpdateWebhookRequest, UpdateWebhookRequestDict
from ..models.verify_webhook_request import VerifyWebhookRequest, VerifyWebhookRequestDict
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server, auth)

    def activate_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1WebhooksRotateSecretActivateResponse:
        """Promotes the prepared signing secret to current, returns it once, and signs every delivery with both the new
        and previous secrets for one hour. Call retire after the receiver has completed its rollout. The current secret
        remains available through the existing immediate rotate-secret route for emergency replacement.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination with the activated signing secret

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required Account
                access denied Webhook endpoint not found The request timed out; reuse the same Idempotency-Key to learn
                whether it completed No staged secret is prepared, or the previous signing secret is still in its
                bounded overlap window. A keyed request can also return idempotency_in_progress while the same request
                is running. The Idempotency-Key was already used with a different request body Account is locked Rate
                limit exceeded Unexpected server error Redis-backed authenticated rate limiter unavailable ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.activate_webhook_secret(
                id_, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def create_webhook(
        self,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Creates a pending HTTPS webhook destination. The response includes one-time signing_secret and
        verification.token values. Deliveries are not sent until the endpoint is verified, and verification requires the
        destination to answer 2xx to a signed webhook.verification challenge (see POST /api/v1/webhooks/{id}/verify).
        The subscribable event_types and their data payload shapes are described by GET /api/v1/webhooks/events; the
        per-endpoint delivery log is GET /api/v1/webhooks/{id}/deliveries. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap. Delivery signing: each delivery request carries one or more
        HMAC-SHA256 signatures in the x-0xinsider-signature header as comma-separated v1= candidates. During staged
        rotation, the current and previous signing secrets are both signed for one hour; while 0xinsider rotates the key
        every signing secret is derived from, each also signs under the previous key, so the secret you hold keeps
        verifying. Up to four candidates; accept any valid candidate. Each candidate is HMAC-SHA256(signing_secret,
        "."). The signed is sent separately as x-0xinsider-timestamp (unix seconds). To verify a delivery: read
        x-0xinsider-timestamp, reject it if it differs from the current time by more than 300 seconds, recompute each
        candidate over "." with the active secrets, and compare using a constant-time comparison. Each delivery also
        carries x-0xinsider-event-id, x-0xinsider-event-type, x-0xinsider-delivery-id, and x-0xinsider-delivery-attempt
        headers. Retries and disabling: ordinary transient delivery failures use stable jitter between half and the
        existing 60, 120, 240, 480, 960, 1920 and 3600-second upper bounds (retry_policy.retry_horizon_seconds = 7380);
        on 408, 429, or 5xx, a valid Retry-After delta-seconds or HTTP-date replaces that one wait and is clamped to
        60–3600 seconds, while missing, malformed, past, or non-retryable-response hints use the ordinary schedule. The
        delivery still has eight attempts (retry_policy.max_attempts), and an eighth failure becomes dead_letter.

        Args:
            body: Webhook destination to create.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. The request
                body is over 1048576 bytes. error.code is bad_request, error.reason is payload_too_large and error.param
                is body. The body was not sent as Content-Type: application/json. error.code is bad_request,
                error.reason is unsupported_media_type and error.param is content-type. An Idempotency-Key request with
                the same body is still in progress. Retry shortly with the same key and body. The Idempotency-Key was
                already used with a different request body. Account is locked Rate limit exceeded. Three independent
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.create_webhook(
                body,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def create_webhook_verification_attempt(
        self,
        id_: int,
        body: CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksVerificationAttemptsResponse:
        """Additive asynchronous consent flow; the legacy POST /verify keeps its synchronous 200/422 behavior and retry
        policy. Commits one durable attempt and returns 202 without awaiting DNS or the receiver. Send the original
        verification_token. Optional Idempotency-Key replays the original admission response for the same endpoint/token
        identity; a changed request returns 422 and an in-flight matching key returns 409. Different keys for the same
        token revision recover the same attempt, including terminal attempts, without new receiver work. Poll status_url
        for current state; 202 is admission, not activation. A supervised worker sends the existing signed
        webhook.verification body with an additional verification_attempt_id and x-0xinsider-verification-attempt
        header, stable across at-least-once retries. Verify the timestamp/raw-body HMAC and answer 2xx. DNS is
        public-address-pinned; redirects and proxies are refused and response bodies are not read.
        Timeout/transport/429/5xx failures retry at most 4 attempts, with 5/15/45-second waits, until the earlier token
        deadline or 15-minute horizon. Other receiver statuses and URL/security refusals are terminal. Activation
        requires current owner eligibility, endpoint/token/URL/signing identity, unexpired attempt/token and valid
        lease. Configuration changes or disable/delete cancel obsolete work. Terminal ciphertext is erased; status
        exposes no token, signing secret, address or receiver body. History is available for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Original verification token; never use the signing secret here.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Durable admission; poll status_url for activation or terminal outcome.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type.
                Idempotency-Key already used with a different endpoint/token request identity Account is locked Rate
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown Matching idempotency operation is in progress
                or the endpoint is not pending verification ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.create_webhook_verification_attempt(
                id_,
                body,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def delete_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Soft-deletes a webhook destination owned by the authenticated API key user. Existing delivery audit rows
        remain retained.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied Resource not found The handler did not answer inside
                the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. An Idempotency-Key
                request with the same body is still in progress. Retry shortly with the same key and body. The
                Idempotency-Key was already used with a different request body. Account is locked Rate limit exceeded.
                Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on
                every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp
                only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE
                the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with
                or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on
                Max, reserved before any item is executed. A batch with N requested items costs N item units, including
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.delete_webhook(
                id_,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def get_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Returns one webhook destination owned by the authenticated API key user.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied Resource not found The handler did not answer inside
                the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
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
            self._with_raw_response.get_webhook(
                id_, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_webhook_verification_attempt(
        self,
        id_: int,
        attempt_id: UUID,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksVerificationAttemptsResponse:
        """Fresh primary-database status for one attempt owned by the authenticated account and webhook. queued/running
        means consent is pending; only verified activates the unchanged endpoint after receiver 2xx.
        failed/cancelled/expired are terminal. Polling never issues a challenge or restarts work. At expiry the read
        reports expired immediately, even before the worker persists expiry. A missing, deleted or cross-owner
        endpoint/attempt returns 404. Outcomes and actual HTTP status are sanitized; no token, ciphertext, signing
        secret, destination address or receiver response body is returned. Terminal history is retained for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            attempt_id: Verification attempt UUID returned by admission. Must belong to this webhook and account.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current sanitized attempt state

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type.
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
            self._with_raw_response.get_webhook_verification_attempt(
                id_, attempt_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def list_webhook_deliveries(
        self,
        id_: int,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksDeliveriesResponse:
        """Recent delivery attempts for one webhook destination owned by the authenticated API key user, newest first,
        with opaque cursor pagination. Returns 404 (identical to an unknown id) when the endpoint is not owned by the
        caller, so a non-owner cannot tell an owned-but-empty log apart from someone else's endpoint. Delivery rows omit
        the request body and signing secret. next_attempt_at is when a pending or retry delivery is next attempted;
        retry_schedule_reason says whether the queue is following receiver_retry_after, transient_failure,
        permanent_or_auth_failure, manual_redelivery, or configuration_changed; both are null while an attempt is in
        flight and once the delivery is delivered or dead_letter. A delivery keeps the existing eight-attempt budget,
        endpoint failure budget, fairness limits, and ordinary 7380-second upper-bound schedule; see POST
        /api/v1/webhooks for the bounded Retry-After policy. Resend a dead_letter delivery with POST
        /api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            cursor: Opaque pagination cursor returned as next_cursor by a prior response. Omit to fetch the newest page.
            limit: Maximum delivery rows to return per page. Out-of-range values are clamped to 1..100.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook delivery log page

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_webhook_deliveries(
                id_, cursor=cursor, limit=limit, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def list_webhook_events(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksEventsResponse:
        """Self-describing catalog of every webhook event type: its description, data payload shape, and whether it is
        active (has a firing producer) or dormant (subscribable but not yet delivered; no event type is dormant today).
        The catalog is identical for every authenticated key and exposes no owner-scoped data. Pro-only event types
        (large_trades_inserted, whale_trades_inserted, wallet_grade_changed, suspicious_trade_flagged,
        insider_radar_flag_raised, sharp_money_flow_detected, smart_money_flow_detected) appear in the catalog but only
        deliver to API keys on an active Pro subscription. Export lifecycle event types (export_job_ready,
        export_job_failed, export_job_expired, export_job_cancelled) are owner-scoped to the API-key account that
        created the export and contain no download URL; use the authorized export status and download routes.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook event catalog

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied The handler did not answer inside the server's
                30-second timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
                error.retry_at; on a mutation it carries neither, because the request may have completed on the server:
                check its state before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.list_webhook_events(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def list_webhooks(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponse:
        """Returns webhook destinations owned by the authenticated API key user. Deleted endpoints are omitted; an
        endpoint paused with PATCH or disabled after consecutive failures is listed with status disabled. Subscribable
        event_types and their payload shapes are described by GET /api/v1/webhooks/events. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination list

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
            self._with_raw_response.list_webhooks(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def prepare_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1WebhooksRotateSecretPrepareResponse:
        """Creates a pending signing secret while the current secret remains active. Deploy the returned one-time
        signing_secret to the receiver before calling activate. The response exposes secret_rotation.status=pending; an
        existing pending secret is returned again so a lost response can be recovered safely.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination with the prepared signing secret

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required Account
                access denied Webhook endpoint not found The request timed out; reuse the same Idempotency-Key to learn
                whether it completed The previous signing secret is still in its bounded overlap window; retire it
                before preparing another staged secret. A keyed request can also return idempotency_in_progress while
                the same request is running. The Idempotency-Key was already used with a different request body Account
                is locked Rate limit exceeded Unexpected server error Redis-backed authenticated rate limiter
                unavailable ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.prepare_webhook_secret(
                id_, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def redeliver_webhook_delivery(
        self,
        id_: int,
        delivery_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksDeliveriesRedeliverResponse:
        """Returns one dead_letter delivery to the delivery queue with a fresh attempt budget: status becomes pending,
        attempt_count resets to 0, and next_attempt_at is now, so the delivery worker claims it like any queued
        delivery, under the same per-owner and per-origin concurrency limits. Use it after a failed delivery exhausts
        its retries, or after re-enabling an endpoint whose queued deliveries were dead-lettered when it was disabled:
        PATCH /api/v1/webhooks/{id} {"enabled": true} resends nothing by itself. The resend is signed with the
        endpoint's current signing secret and sent to its current URL, and keeps the delivery's event_id and
        idempotency-key header, so a receiver that already processed the event can deduplicate it;
        x-0xinsider-delivery-attempt starts again at 1. last_response_status and last_error keep the previous failure
        until the next attempt records its own. Returns 409 when the delivery is already delivered or still queued
        (pending, retry, or processing), or when the endpoint would not receive it (disabled, not verified, or no longer
        subscribed to the delivery's event_type); error.message names the step that lets the same request succeed.
        Returns 404 for an endpoint or delivery the caller does not own, including a delivery removed by the seven-day
        retention of delivered and dead_letter history.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            delivery_id: Delivery id from GET /api/v1/webhooks/{id}/deliveries. It must belong to the webhook endpoint
                named by id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The requeued delivery, in the same shape as one GET /api/v1/webhooks/{id}/deliveries row.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The webhook endpoint is
                not owned by the caller or was deleted, or the delivery does not belong to that endpoint or was removed
                by retention. The handler did not answer inside the server's 30-second timeout. error.code is
                request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it
                carries neither, because the request may have completed on the server: check its state before repeating
                it, and reuse its Idempotency-Key. The delivery cannot be requeued in its current state. error.param is
                delivery_id when the delivery itself is the cause (already delivered, or still queued) and endpoint when
                the endpoint would not receive it (disabled, not verified, or no longer subscribed to its event_type);
                error.message names the fix. error.reason is idempotency_in_progress while the same keyed request is
                still running. The Idempotency-Key was already used with a different request body. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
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
            self._with_raw_response.redeliver_webhook_delivery(
                id_,
                delivery_id,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def retire_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiV1WebhooksRotateSecretRetireResponse:
        """Ends the one-hour dual-signature overlap and removes the previous signing secret from future delivery
        authorization. Call this after the receiver accepts the activated secret. The operation is idempotent and does
        not return signing_secret.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination after the previous signing secret is retired

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required Account
                access denied Webhook endpoint not found The request timed out; reuse the same Idempotency-Key to learn
                whether it completed A keyed request with the same body is still in progress; retry with the same key
                and body. The Idempotency-Key was already used with a different request body Account is locked Rate
                limit exceeded Unexpected server error Redis-backed authenticated rate limiter unavailable ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.retire_webhook_secret(
                id_, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    def rotate_webhook_secret(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksRotateSecretResponse:
        """Rotates the endpoint signing secret and returns the new signing_secret once in the response. Returns 409 with
        error.reason=webhook_delivery_in_progress while a live delivery freezes the current signing nonce; retry after
        it completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The same idempotent mutation is still running, or this destination has an active
                delivery whose signing secret cannot rotate until its request completes. Branch on error.reason. The
                Idempotency-Key was already used with a different request body. Account is locked Rate limit exceeded.
                Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on
                every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp
                only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE
                the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with
                or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on
                Max, reserved before any item is executed. A batch with N requested items costs N item units, including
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.rotate_webhook_secret(
                id_,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def update_webhook(
        self,
        id_: int,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Updates name, HTTPS URL, event types, or enabled state. URL changes force pending_verification and return a
        new verification token; the new destination must answer 2xx to the signed webhook.verification challenge before
        deliveries resume. A URL change returns 409 with error.reason=webhook_delivery_in_progress while this
        destination has an active delivery; retry the same mutation after that request completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Webhook fields to replace or preserve.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type. The
                same idempotent mutation is still running, or this destination has an active delivery whose frozen URL
                cannot change until its request completes. Branch on error.reason. The Idempotency-Key was already used
                with a different request body. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.update_webhook(
                id_,
                body,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    def verify_webhook(
        self,
        id_: int,
        body: VerifyWebhookRequest | VerifyWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksVerifyResponse:
        """Activates a pending webhook destination. Two conditions must both hold: the one-time verification token
        matches and has not expired, AND the destination answers 2xx to a signed challenge this operation POSTs to the
        endpoint's stored url. The challenge body is {"type":"webhook.verification","token":"","webhook_id":}. It
        carries x-0xinsider-event-type: webhook.verification plus the same x-0xinsider-timestamp and
        x-0xinsider-signature headers a delivery carries, signed with that endpoint's signing_secret, so verify it
        exactly as you verify a delivery. Answer any 2xx within 10 seconds; the challenge response body is never read,
        and the challenge follows no redirects. A status outside 2xx, no answer within 10 seconds, or a url that does
        not resolve to a publicly routable address leaves status at pending_verification and returns 422. The token
        alone never activates an endpoint.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: One-time verification token for the pending webhook.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type. The
                destination did not pass the verification challenge, so status stays pending_verification and no event
                is ever delivered to it. error.code is bad_request and error.param is url; error.message names which
                outcome occurred: the destination answered a status outside 2xx, it did not answer within the 10-second
                challenge budget, or its url did not resolve to a publicly routable address. The destination's response
                body and its resolved address are never echoed. Retry with the same token once the destination answers
                the challenge. Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute
                per user on Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the
                caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping,
                tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute
                request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes
                only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A
                batch with N requested items costs N item units, including duplicate and invalid items. 2500 = 100
                requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy
                through the request limiter at all: a caller may spend their plan's entire request minute on full
                25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.verify_webhook(
                id_, body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server, auth)

    async def activate_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1WebhooksRotateSecretActivateResponse:
        """Promotes the prepared signing secret to current, returns it once, and signs every delivery with both the new
        and previous secrets for one hour. Call retire after the receiver has completed its rollout. The current secret
        remains available through the existing immediate rotate-secret route for emergency replacement.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination with the activated signing secret

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required Account
                access denied Webhook endpoint not found The request timed out; reuse the same Idempotency-Key to learn
                whether it completed No staged secret is prepared, or the previous signing secret is still in its
                bounded overlap window. A keyed request can also return idempotency_in_progress while the same request
                is running. The Idempotency-Key was already used with a different request body Account is locked Rate
                limit exceeded Unexpected server error Redis-backed authenticated rate limiter unavailable ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.activate_webhook_secret(
                id_, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def create_webhook(
        self,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Creates a pending HTTPS webhook destination. The response includes one-time signing_secret and
        verification.token values. Deliveries are not sent until the endpoint is verified, and verification requires the
        destination to answer 2xx to a signed webhook.verification challenge (see POST /api/v1/webhooks/{id}/verify).
        The subscribable event_types and their data payload shapes are described by GET /api/v1/webhooks/events; the
        per-endpoint delivery log is GET /api/v1/webhooks/{id}/deliveries. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap. Delivery signing: each delivery request carries one or more
        HMAC-SHA256 signatures in the x-0xinsider-signature header as comma-separated v1= candidates. During staged
        rotation, the current and previous signing secrets are both signed for one hour; while 0xinsider rotates the key
        every signing secret is derived from, each also signs under the previous key, so the secret you hold keeps
        verifying. Up to four candidates; accept any valid candidate. Each candidate is HMAC-SHA256(signing_secret,
        "."). The signed is sent separately as x-0xinsider-timestamp (unix seconds). To verify a delivery: read
        x-0xinsider-timestamp, reject it if it differs from the current time by more than 300 seconds, recompute each
        candidate over "." with the active secrets, and compare using a constant-time comparison. Each delivery also
        carries x-0xinsider-event-id, x-0xinsider-event-type, x-0xinsider-delivery-id, and x-0xinsider-delivery-attempt
        headers. Retries and disabling: ordinary transient delivery failures use stable jitter between half and the
        existing 60, 120, 240, 480, 960, 1920 and 3600-second upper bounds (retry_policy.retry_horizon_seconds = 7380);
        on 408, 429, or 5xx, a valid Retry-After delta-seconds or HTTP-date replaces that one wait and is clamped to
        60–3600 seconds, while missing, malformed, past, or non-retryable-response hints use the ordinary schedule. The
        delivery still has eight attempts (retry_policy.max_attempts), and an eighth failure becomes dead_letter.

        Args:
            body: Webhook destination to create.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The handler did not answer
                inside the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response
                carries Retry-After and error.retry_at; on a mutation it carries neither, because the request may have
                completed on the server: check its state before repeating it, and reuse its Idempotency-Key. The request
                body is over 1048576 bytes. error.code is bad_request, error.reason is payload_too_large and error.param
                is body. The body was not sent as Content-Type: application/json. error.code is bad_request,
                error.reason is unsupported_media_type and error.param is content-type. An Idempotency-Key request with
                the same body is still in progress. Retry shortly with the same key and body. The Idempotency-Key was
                already used with a different request body. Account is locked Rate limit exceeded. Three independent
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.create_webhook(
                body,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def create_webhook_verification_attempt(
        self,
        id_: int,
        body: CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksVerificationAttemptsResponse:
        """Additive asynchronous consent flow; the legacy POST /verify keeps its synchronous 200/422 behavior and retry
        policy. Commits one durable attempt and returns 202 without awaiting DNS or the receiver. Send the original
        verification_token. Optional Idempotency-Key replays the original admission response for the same endpoint/token
        identity; a changed request returns 422 and an in-flight matching key returns 409. Different keys for the same
        token revision recover the same attempt, including terminal attempts, without new receiver work. Poll status_url
        for current state; 202 is admission, not activation. A supervised worker sends the existing signed
        webhook.verification body with an additional verification_attempt_id and x-0xinsider-verification-attempt
        header, stable across at-least-once retries. Verify the timestamp/raw-body HMAC and answer 2xx. DNS is
        public-address-pinned; redirects and proxies are refused and response bodies are not read.
        Timeout/transport/429/5xx failures retry at most 4 attempts, with 5/15/45-second waits, until the earlier token
        deadline or 15-minute horizon. Other receiver statuses and URL/security refusals are terminal. Activation
        requires current owner eligibility, endpoint/token/URL/signing identity, unexpired attempt/token and valid
        lease. Configuration changes or disable/delete cancel obsolete work. Terminal ciphertext is erased; status
        exposes no token, signing secret, address or receiver body. History is available for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Original verification token; never use the signing secret here.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Durable admission; poll status_url for activation or terminal outcome.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type.
                Idempotency-Key already used with a different endpoint/token request identity Account is locked Rate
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown Matching idempotency operation is in progress
                or the endpoint is not pending verification ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.create_webhook_verification_attempt(
                id_,
                body,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def delete_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Soft-deletes a webhook destination owned by the authenticated API key user. Existing delivery audit rows
        remain retained.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied Resource not found The handler did not answer inside
                the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. An Idempotency-Key
                request with the same body is still in progress. Retry shortly with the same key and body. The
                Idempotency-Key was already used with a different request body. Account is locked Rate limit exceeded.
                Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on
                every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp
                only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE
                the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with
                or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on
                Max, reserved before any item is executed. A batch with N requested items costs N item units, including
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_webhook(
                id_,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def get_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Returns one webhook destination owned by the authenticated API key user.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied Resource not found The handler did not answer inside
                the server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
                Retry-After and error.retry_at; on a mutation it carries neither, because the request may have completed
                on the server: check its state before repeating it, and reuse its Idempotency-Key. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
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
            await self._with_raw_response.get_webhook(
                id_, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_webhook_verification_attempt(
        self,
        id_: int,
        attempt_id: UUID,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksVerificationAttemptsResponse:
        """Fresh primary-database status for one attempt owned by the authenticated account and webhook. queued/running
        means consent is pending; only verified activates the unchanged endpoint after receiver 2xx.
        failed/cancelled/expired are terminal. Polling never issues a challenge or restarts work. At expiry the read
        reports expired immediately, even before the worker persists expiry. A missing, deleted or cross-owner
        endpoint/attempt returns 404. Outcomes and actual HTTP status are sanitized; no token, ciphertext, signing
        secret, destination address or receiver response body is returned. Terminal history is retained for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            attempt_id: Verification attempt UUID returned by admission. Must belong to this webhook and account.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current sanitized attempt state

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type.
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
            await self._with_raw_response.get_webhook_verification_attempt(
                id_, attempt_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def list_webhook_deliveries(
        self,
        id_: int,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksDeliveriesResponse:
        """Recent delivery attempts for one webhook destination owned by the authenticated API key user, newest first,
        with opaque cursor pagination. Returns 404 (identical to an unknown id) when the endpoint is not owned by the
        caller, so a non-owner cannot tell an owned-but-empty log apart from someone else's endpoint. Delivery rows omit
        the request body and signing secret. next_attempt_at is when a pending or retry delivery is next attempted;
        retry_schedule_reason says whether the queue is following receiver_retry_after, transient_failure,
        permanent_or_auth_failure, manual_redelivery, or configuration_changed; both are null while an attempt is in
        flight and once the delivery is delivered or dead_letter. A delivery keeps the existing eight-attempt budget,
        endpoint failure budget, fairness limits, and ordinary 7380-second upper-bound schedule; see POST
        /api/v1/webhooks for the bounded Retry-After policy. Resend a dead_letter delivery with POST
        /api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            cursor: Opaque pagination cursor returned as next_cursor by a prior response. Omit to fetch the newest page.
            limit: Maximum delivery rows to return per page. Out-of-range values are clamped to 1..100.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook delivery log page

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_webhook_deliveries(
                id_, cursor=cursor, limit=limit, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def list_webhook_events(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksEventsResponse:
        """Self-describing catalog of every webhook event type: its description, data payload shape, and whether it is
        active (has a firing producer) or dormant (subscribable but not yet delivered; no event type is dormant today).
        The catalog is identical for every authenticated key and exposes no owner-scoped data. Pro-only event types
        (large_trades_inserted, whale_trades_inserted, wallet_grade_changed, suspicious_trade_flagged,
        insider_radar_flag_raised, sharp_money_flow_detected, smart_money_flow_detected) appear in the catalog but only
        deliver to API keys on an active Pro subscription. Export lifecycle event types (export_job_ready,
        export_job_failed, export_job_expired, export_job_cancelled) are owner-scoped to the API-key account that
        created the export and contain no download URL; use the authorized export status and download routes.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook event catalog

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied The handler did not answer inside the server's
                30-second timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
                error.retry_at; on a mutation it carries neither, because the request may have completed on the server:
                check its state before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.list_webhook_events(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def list_webhooks(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponse:
        """Returns webhook destinations owned by the authenticated API key user. Deleted endpoints are omitted; an
        endpoint paused with PATCH or disabled after consecutive failures is listed with status disabled. Subscribable
        event_types and their payload shapes are described by GET /api/v1/webhooks/events. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination list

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
            await self._with_raw_response.list_webhooks(
                x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def prepare_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1WebhooksRotateSecretPrepareResponse:
        """Creates a pending signing secret while the current secret remains active. Deploy the returned one-time
        signing_secret to the receiver before calling activate. The response exposes secret_rotation.status=pending; an
        existing pending secret is returned again so a lost response can be recovered safely.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination with the prepared signing secret

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required Account
                access denied Webhook endpoint not found The request timed out; reuse the same Idempotency-Key to learn
                whether it completed The previous signing secret is still in its bounded overlap window; retire it
                before preparing another staged secret. A keyed request can also return idempotency_in_progress while
                the same request is running. The Idempotency-Key was already used with a different request body Account
                is locked Rate limit exceeded Unexpected server error Redis-backed authenticated rate limiter
                unavailable ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.prepare_webhook_secret(
                id_, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def redeliver_webhook_delivery(
        self,
        id_: int,
        delivery_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksDeliveriesRedeliverResponse:
        """Returns one dead_letter delivery to the delivery queue with a fresh attempt budget: status becomes pending,
        attempt_count resets to 0, and next_attempt_at is now, so the delivery worker claims it like any queued
        delivery, under the same per-owner and per-origin concurrency limits. Use it after a failed delivery exhausts
        its retries, or after re-enabling an endpoint whose queued deliveries were dead-lettered when it was disabled:
        PATCH /api/v1/webhooks/{id} {"enabled": true} resends nothing by itself. The resend is signed with the
        endpoint's current signing secret and sent to its current URL, and keeps the delivery's event_id and
        idempotency-key header, so a receiver that already processed the event can deduplicate it;
        x-0xinsider-delivery-attempt starts again at 1. last_response_status and last_error keep the previous failure
        until the next attempt records its own. Returns 409 when the delivery is already delivered or still queued
        (pending, retry, or processing), or when the endpoint would not receive it (disabled, not verified, or no longer
        subscribed to the delivery's event_type); error.message names the step that lets the same request succeed.
        Returns 404 for an endpoint or delivery the caller does not own, including a delivery removed by the seven-day
        retention of delivered and dead_letter history.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            delivery_id: Delivery id from GET /api/v1/webhooks/{id}/deliveries. It must belong to the webhook endpoint
                named by id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The requeued delivery, in the same shape as one GET /api/v1/webhooks/{id}/deliveries row.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The webhook endpoint is
                not owned by the caller or was deleted, or the delivery does not belong to that endpoint or was removed
                by retention. The handler did not answer inside the server's 30-second timeout. error.code is
                request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it
                carries neither, because the request may have completed on the server: check its state before repeating
                it, and reuse its Idempotency-Key. The delivery cannot be requeued in its current state. error.param is
                delivery_id when the delivery itself is the cause (already delivered, or still queued) and endpoint when
                the endpoint would not receive it (disabled, not verified, or no longer subscribed to its event_type);
                error.message names the fix. error.reason is idempotency_in_progress while the same keyed request is
                still running. The Idempotency-Key was already used with a different request body. Account is locked
                Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max
                (sliding window), on every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP
                endpoint /api/v1/mcp only tools/call is counted: initialize, ping, tools/list, notifications, and the
                GET, HEAD and DELETE the endpoint answers 405 spend no per-minute request, no monthly quota and no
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
            await self._with_raw_response.redeliver_webhook_delivery(
                id_,
                delivery_id,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def retire_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiV1WebhooksRotateSecretRetireResponse:
        """Ends the one-hour dual-signature overlap and removes the previous signing secret from future delivery
        authorization. Call this after the receiver accepts the activated secret. The operation is idempotent and does
        not return signing_secret.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination after the previous signing secret is retired

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required Account
                access denied Webhook endpoint not found The request timed out; reuse the same Idempotency-Key to learn
                whether it completed A keyed request with the same body is still in progress; retry with the same key
                and body. The Idempotency-Key was already used with a different request body Account is locked Rate
                limit exceeded Unexpected server error Redis-backed authenticated rate limiter unavailable ``error`` is
                ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.retire_webhook_secret(
                id_, idempotency_key=idempotency_key, request_options=request_options
            ),
        )

    async def rotate_webhook_secret(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksRotateSecretResponse:
        """Rotates the endpoint signing secret and returns the new signing_secret once in the response. Returns 409 with
        error.reason=webhook_delivery_in_progress while a live delivery freezes the current signing nonce; retry after
        it completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The same idempotent mutation is still running, or this destination has an active
                delivery whose signing secret cannot rotate until its request completes. Branch on error.reason. The
                Idempotency-Key was already used with a different request body. Account is locked Rate limit exceeded.
                Three independent budgets. (1) 100 requests/minute per user on Pro, 200 on Max (sliding window), on
                every authenticated route; RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp
                only tools/call is counted: initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE
                the endpoint answers 405 spend no per-minute request, no monthly quota and no pay-as-you-go usage, with
                or without a key. (2) On the BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on
                Max, reserved before any item is executed. A batch with N requested items costs N item units, including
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.rotate_webhook_secret(
                id_,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def update_webhook(
        self,
        id_: int,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksResponseWithoutHasMore:
        """Updates name, HTTPS URL, event types, or enabled state. URL changes force pending_verification and return a
        new verification token; the new destination must answer 2xx to the signed webhook.verification challenge before
        deliveries resume. A URL change returns 409 with error.reason=webhook_delivery_in_progress while this
        destination has an active delivery; retry the same mutation after that request completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Webhook fields to replace or preserve.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type. The
                same idempotent mutation is still running, or this destination has an active delivery whose frozen URL
                cannot change until its request completes. Branch on error.reason. The Idempotency-Key was already used
                with a different request body. Account is locked Rate limit exceeded. Three independent budgets. (1) 100
                requests/minute per user on Pro, 200 on Max (sliding window), on every authenticated route;
                RateLimit-Limit reports the caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted:
                initialize, ping, tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend
                no per-minute request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the
                BATCH routes only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item
                is executed. A batch with N requested items costs N item units, including duplicate and invalid items.
                2500 = 100 requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a
                key can buy through the request limiter at all: a caller may spend their plan's entire request minute on
                full 25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_webhook(
                id_,
                body,
                x_query_validation=x_query_validation,
                idempotency_key=idempotency_key,
                request_options=request_options,
            ),
        )

    async def verify_webhook(
        self,
        id_: int,
        body: VerifyWebhookRequest | VerifyWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1WebhooksVerifyResponse:
        """Activates a pending webhook destination. Two conditions must both hold: the one-time verification token
        matches and has not expired, AND the destination answers 2xx to a signed challenge this operation POSTs to the
        endpoint's stored url. The challenge body is {"type":"webhook.verification","token":"","webhook_id":}. It
        carries x-0xinsider-event-type: webhook.verification plus the same x-0xinsider-timestamp and
        x-0xinsider-signature headers a delivery carries, signed with that endpoint's signing_secret, so verify it
        exactly as you verify a delivery. Answer any 2xx within 10 seconds; the challenge response body is never read,
        and the challenge follows no redirects. A status outside 2xx, no answer within 10 seconds, or a url that does
        not resolve to a publicly routable address leaves status at pending_verification and returns 422. The token
        alone never activates an endpoint.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: One-time verification token for the pending webhook.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Webhook destination

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The request body is over 1048576 bytes. error.code is bad_request, error.reason is
                payload_too_large and error.param is body. The body was not sent as Content-Type: application/json.
                error.code is bad_request, error.reason is unsupported_media_type and error.param is content-type. The
                destination did not pass the verification challenge, so status stays pending_verification and no event
                is ever delivered to it. error.code is bad_request and error.param is url; error.message names which
                outcome occurred: the destination answered a status outside 2xx, it did not answer within the 10-second
                challenge budget, or its url did not resolve to a publicly routable address. The destination's response
                body and its resolved address are never echoed. Retry with the same token once the destination answers
                the challenge. Account is locked Rate limit exceeded. Three independent budgets. (1) 100 requests/minute
                per user on Pro, 200 on Max (sliding window), on every authenticated route; RateLimit-Limit reports the
                caller's. On the remote MCP endpoint /api/v1/mcp only tools/call is counted: initialize, ping,
                tools/list, notifications, and the GET, HEAD and DELETE the endpoint answers 405 spend no per-minute
                request, no monthly quota and no pay-as-you-go usage, with or without a key. (2) On the BATCH routes
                only: 2500 batch item units/minute per user on Pro, 5000 on Max, reserved before any item is executed. A
                batch with N requested items costs N item units, including duplicate and invalid items. 2500 = 100
                requests x 25 items per batch on Pro, 5000 = 200 x 25 on Max, which is the most item work a key can buy
                through the request limiter at all: a caller may spend their plan's entire request minute on full
                25-item batches without the item budget being what stops them. The REQUEST budget is the effective
                ceiling, and batching is never the more expensive choice. The item budget can still deny at a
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
                X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.verify_webhook(
                id_, body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def activate_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WebhooksRotateSecretActivateResponse, ActivateWebhookSecretErrorBody]:
        """Promotes the prepared signing secret to current, returns it once, and signs every delivery with both the new
        and previous secrets for one hour. Call retire after the receiver has completed its rollout. The current secret
        remains available through the existing immediate rotate-secret route for emergency replacement.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret/activate"),
            path_params=[param[int]("id", id_)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksRotateSecretActivateResponse],
            error_mapper=activate_webhook_secret_error_mapper,
            request_options=request_options,
        )

    def create_webhook(
        self,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, CreateWebhookErrorBody]:
        """Creates a pending HTTPS webhook destination. The response includes one-time signing_secret and
        verification.token values. Deliveries are not sent until the endpoint is verified, and verification requires the
        destination to answer 2xx to a signed webhook.verification challenge (see POST /api/v1/webhooks/{id}/verify).
        The subscribable event_types and their data payload shapes are described by GET /api/v1/webhooks/events; the
        per-endpoint delivery log is GET /api/v1/webhooks/{id}/deliveries. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap. Delivery signing: each delivery request carries one or more
        HMAC-SHA256 signatures in the x-0xinsider-signature header as comma-separated v1= candidates. During staged
        rotation, the current and previous signing secrets are both signed for one hour; while 0xinsider rotates the key
        every signing secret is derived from, each also signs under the previous key, so the secret you hold keeps
        verifying. Up to four candidates; accept any valid candidate. Each candidate is HMAC-SHA256(signing_secret,
        "."). The signed is sent separately as x-0xinsider-timestamp (unix seconds). To verify a delivery: read
        x-0xinsider-timestamp, reject it if it differs from the current time by more than 300 seconds, recompute each
        candidate over "." with the active secrets, and compare using a constant-time comparison. Each delivery also
        carries x-0xinsider-event-id, x-0xinsider-event-type, x-0xinsider-delivery-id, and x-0xinsider-delivery-attempt
        headers. Retries and disabling: ordinary transient delivery failures use stable jitter between half and the
        existing 60, 120, 240, 480, 960, 1920 and 3600-second upper bounds (retry_policy.retry_horizon_seconds = 7380);
        on 408, 429, or 5xx, a valid Retry-After delta-seconds or HTTP-date replaces that one wait and is clamped to
        60–3600 seconds, while missing, malformed, past, or non-retryable-response hints use the ordinary schedule. The
        delivery still has eight attempts (retry_policy.max_attempts), and an eighth failure becomes dead_letter.

        Args:
            body: Webhook destination to create.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[CreateWebhookRequest | CreateWebhookRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    def create_webhook_verification_attempt(
        self,
        id_: int,
        body: CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksVerificationAttemptsResponse, CreateWebhookVerificationAttemptErrorBody]:
        """Additive asynchronous consent flow; the legacy POST /verify keeps its synchronous 200/422 behavior and retry
        policy. Commits one durable attempt and returns 202 without awaiting DNS or the receiver. Send the original
        verification_token. Optional Idempotency-Key replays the original admission response for the same endpoint/token
        identity; a changed request returns 422 and an in-flight matching key returns 409. Different keys for the same
        token revision recover the same attempt, including terminal attempts, without new receiver work. Poll status_url
        for current state; 202 is admission, not activation. A supervised worker sends the existing signed
        webhook.verification body with an additional verification_attempt_id and x-0xinsider-verification-attempt
        header, stable across at-least-once retries. Verify the timestamp/raw-body HMAC and answer 2xx. DNS is
        public-address-pinned; redirects and proxies are refused and response bodies are not read.
        Timeout/transport/429/5xx failures retry at most 4 attempts, with 5/15/45-second waits, until the earlier token
        deadline or 15-minute horizon. Other receiver statuses and URL/security refusals are terminal. Activation
        requires current owner eligibility, endpoint/token/URL/signing identity, unexpired attempt/token and valid
        lease. Configuration changes or disable/delete cancel obsolete work. Terminal ciphertext is erased; status
        exposes no token, signing secret, address or receiver body. History is available for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Original verification token; never use the signing secret here.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/verification-attempts"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksVerificationAttemptsResponse],
            error_mapper=create_webhook_verification_attempt_error_mapper,
            request_options=request_options,
        )

    def delete_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, DeleteWebhookErrorBody]:
        """Soft-deletes a webhook destination owned by the authenticated API key user. Existing delivery audit rows
        remain retained.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    def get_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, GetWebhookErrorBody]:
        """Returns one webhook destination owned by the authenticated API key user.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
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
            url_template=self._server.default("/api/v1/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=get_webhook_error_mapper,
            request_options=request_options,
        )

    def get_webhook_verification_attempt(
        self,
        id_: int,
        attempt_id: UUID,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksVerificationAttemptsResponse, GetWebhookVerificationAttemptErrorBody]:
        """Fresh primary-database status for one attempt owned by the authenticated account and webhook. queued/running
        means consent is pending; only verified activates the unchanged endpoint after receiver 2xx.
        failed/cancelled/expired are terminal. Polling never issues a challenge or restarts work. At expiry the read
        reports expired immediately, even before the worker persists expiry. A missing, deleted or cross-owner
        endpoint/attempt returns 404. Outcomes and actual HTTP status are sanitized; no token, ciphertext, signing
        secret, destination address or receiver response body is returned. Terminal history is retained for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            attempt_id: Verification attempt UUID returned by admission. Must belong to this webhook and account.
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
            url_template=self._server.default("/api/v1/webhooks/{id}/verification-attempts/{attempt_id}"),
            path_params=[param[int]("id", id_), param[UUID]("attempt_id", attempt_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksVerificationAttemptsResponse],
            error_mapper=get_webhook_verification_attempt_error_mapper,
            request_options=request_options,
        )

    def list_webhook_deliveries(
        self,
        id_: int,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]:
        """Recent delivery attempts for one webhook destination owned by the authenticated API key user, newest first,
        with opaque cursor pagination. Returns 404 (identical to an unknown id) when the endpoint is not owned by the
        caller, so a non-owner cannot tell an owned-but-empty log apart from someone else's endpoint. Delivery rows omit
        the request body and signing secret. next_attempt_at is when a pending or retry delivery is next attempted;
        retry_schedule_reason says whether the queue is following receiver_retry_after, transient_failure,
        permanent_or_auth_failure, manual_redelivery, or configuration_changed; both are null while an attempt is in
        flight and once the delivery is delivered or dead_letter. A delivery keeps the existing eight-attempt budget,
        endpoint failure budget, fairness limits, and ordinary 7380-second upper-bound schedule; see POST
        /api/v1/webhooks for the bounded Retry-After policy. Resend a dead_letter delivery with POST
        /api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            cursor: Opaque pagination cursor returned as next_cursor by a prior response. Omit to fetch the newest page.
            limit: Maximum delivery rows to return per page. Out-of-range values are clamped to 1..100.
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
            url_template=self._server.default("/api/v1/webhooks/{id}/deliveries"),
            path_params=[param[int]("id", id_)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksDeliveriesResponse],
            error_mapper=list_webhook_deliveries_error_mapper,
            request_options=request_options,
        )

    def list_webhook_events(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksEventsResponse, ListWebhookEventsErrorBody]:
        """Self-describing catalog of every webhook event type: its description, data payload shape, and whether it is
        active (has a firing producer) or dormant (subscribable but not yet delivered; no event type is dormant today).
        The catalog is identical for every authenticated key and exposes no owner-scoped data. Pro-only event types
        (large_trades_inserted, whale_trades_inserted, wallet_grade_changed, suspicious_trade_flagged,
        insider_radar_flag_raised, sharp_money_flow_detected, smart_money_flow_detected) appear in the catalog but only
        deliver to API keys on an active Pro subscription. Export lifecycle event types (export_job_ready,
        export_job_failed, export_job_expired, export_job_cancelled) are owner-scoped to the API-key account that
        created the export and contain no download URL; use the authorized export status and download routes.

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
            url_template=self._server.default("/api/v1/webhooks/events"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksEventsResponse],
            error_mapper=list_webhook_events_error_mapper,
            request_options=request_options,
        )

    def list_webhooks(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponse, ListWebhooksErrorBody]:
        """Returns webhook destinations owned by the authenticated API key user. Deleted endpoints are omitted; an
        endpoint paused with PATCH or disabled after consecutive failures is listed with status disabled. Subscribable
        event_types and their payload shapes are described by GET /api/v1/webhooks/events. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap.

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
            url_template=self._server.default("/api/v1/webhooks"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksResponse],
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )

    def prepare_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WebhooksRotateSecretPrepareResponse, PrepareWebhookSecretErrorBody]:
        """Creates a pending signing secret while the current secret remains active. Deploy the returned one-time
        signing_secret to the receiver before calling activate. The response exposes secret_rotation.status=pending; an
        existing pending secret is returned again so a lost response can be recovered safely.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret/prepare"),
            path_params=[param[int]("id", id_)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksRotateSecretPrepareResponse],
            error_mapper=prepare_webhook_secret_error_mapper,
            request_options=request_options,
        )

    def redeliver_webhook_delivery(
        self,
        id_: int,
        delivery_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksDeliveriesRedeliverResponse, RedeliverWebhookDeliveryErrorBody]:
        """Returns one dead_letter delivery to the delivery queue with a fresh attempt budget: status becomes pending,
        attempt_count resets to 0, and next_attempt_at is now, so the delivery worker claims it like any queued
        delivery, under the same per-owner and per-origin concurrency limits. Use it after a failed delivery exhausts
        its retries, or after re-enabling an endpoint whose queued deliveries were dead-lettered when it was disabled:
        PATCH /api/v1/webhooks/{id} {"enabled": true} resends nothing by itself. The resend is signed with the
        endpoint's current signing secret and sent to its current URL, and keeps the delivery's event_id and
        idempotency-key header, so a receiver that already processed the event can deduplicate it;
        x-0xinsider-delivery-attempt starts again at 1. last_response_status and last_error keep the previous failure
        until the next attempt records its own. Returns 409 when the delivery is already delivered or still queued
        (pending, retry, or processing), or when the endpoint would not receive it (disabled, not verified, or no longer
        subscribed to the delivery's event_type); error.message names the step that lets the same request succeed.
        Returns 404 for an endpoint or delivery the caller does not own, including a delivery removed by the seven-day
        retention of delivered and dead_letter history.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            delivery_id: Delivery id from GET /api/v1/webhooks/{id}/deliveries. It must belong to the webhook endpoint
                named by id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver"),
            path_params=[param[int]("id", id_), param[int]("delivery_id", delivery_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksDeliveriesRedeliverResponse],
            error_mapper=redeliver_webhook_delivery_error_mapper,
            request_options=request_options,
        )

    def retire_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WebhooksRotateSecretRetireResponse, RetireWebhookSecretErrorBody]:
        """Ends the one-hour dual-signature overlap and removes the previous signing secret from future delivery
        authorization. Call this after the receiver accepts the activated secret. The operation is idempotent and does
        not return signing_secret.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret/retire"),
            path_params=[param[int]("id", id_)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksRotateSecretRetireResponse],
            error_mapper=retire_webhook_secret_error_mapper,
            request_options=request_options,
        )

    def rotate_webhook_secret(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksRotateSecretResponse, RotateWebhookSecretErrorBody]:
        """Rotates the endpoint signing secret and returns the new signing_secret once in the response. Returns 409 with
        error.reason=webhook_delivery_in_progress while a live delivery freezes the current signing nonce; retry after
        it completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksRotateSecretResponse],
            error_mapper=rotate_webhook_secret_error_mapper,
            request_options=request_options,
        )

    def update_webhook(
        self,
        id_: int,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, UpdateWebhookErrorBody]:
        """Updates name, HTTPS URL, event types, or enabled state. URL changes force pending_verification and return a
        new verification token; the new destination must answer 2xx to the signed webhook.verification challenge before
        deliveries resume. A URL change returns 409 with error.reason=webhook_delivery_in_progress while this
        destination has an active delivery; retry the same mutation after that request completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Webhook fields to replace or preserve.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[UpdateWebhookRequest | UpdateWebhookRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )

    def verify_webhook(
        self,
        id_: int,
        body: VerifyWebhookRequest | VerifyWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksVerifyResponse, VerifyWebhookErrorBody]:
        """Activates a pending webhook destination. Two conditions must both hold: the one-time verification token
        matches and has not expired, AND the destination answers 2xx to a signed challenge this operation POSTs to the
        endpoint's stored url. The challenge body is {"type":"webhook.verification","token":"","webhook_id":}. It
        carries x-0xinsider-event-type: webhook.verification plus the same x-0xinsider-timestamp and
        x-0xinsider-signature headers a delivery carries, signed with that endpoint's signing_secret, so verify it
        exactly as you verify a delivery. Answer any 2xx within 10 seconds; the challenge response body is never read,
        and the challenge follows no redirects. A status outside 2xx, no answer within 10 seconds, or a url that does
        not resolve to a publicly routable address leaves status at pending_verification and returns 422. The token
        alone never activates an endpoint.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: One-time verification token for the pending webhook.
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
            url_template=self._server.default("/api/v1/webhooks/{id}/verify"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[VerifyWebhookRequest | VerifyWebhookRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1WebhooksVerifyResponse],
            error_mapper=verify_webhook_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def activate_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WebhooksRotateSecretActivateResponse, ActivateWebhookSecretErrorBody]:
        """Promotes the prepared signing secret to current, returns it once, and signs every delivery with both the new
        and previous secrets for one hour. Call retire after the receiver has completed its rollout. The current secret
        remains available through the existing immediate rotate-secret route for emergency replacement.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret/activate"),
            path_params=[param[int]("id", id_)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksRotateSecretActivateResponse],
            error_mapper=activate_webhook_secret_error_mapper,
            request_options=request_options,
        )

    async def create_webhook(
        self,
        body: CreateWebhookRequest | CreateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, CreateWebhookErrorBody]:
        """Creates a pending HTTPS webhook destination. The response includes one-time signing_secret and
        verification.token values. Deliveries are not sent until the endpoint is verified, and verification requires the
        destination to answer 2xx to a signed webhook.verification challenge (see POST /api/v1/webhooks/{id}/verify).
        The subscribable event_types and their data payload shapes are described by GET /api/v1/webhooks/events; the
        per-endpoint delivery log is GET /api/v1/webhooks/{id}/deliveries. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap. Delivery signing: each delivery request carries one or more
        HMAC-SHA256 signatures in the x-0xinsider-signature header as comma-separated v1= candidates. During staged
        rotation, the current and previous signing secrets are both signed for one hour; while 0xinsider rotates the key
        every signing secret is derived from, each also signs under the previous key, so the secret you hold keeps
        verifying. Up to four candidates; accept any valid candidate. Each candidate is HMAC-SHA256(signing_secret,
        "."). The signed is sent separately as x-0xinsider-timestamp (unix seconds). To verify a delivery: read
        x-0xinsider-timestamp, reject it if it differs from the current time by more than 300 seconds, recompute each
        candidate over "." with the active secrets, and compare using a constant-time comparison. Each delivery also
        carries x-0xinsider-event-id, x-0xinsider-event-type, x-0xinsider-delivery-id, and x-0xinsider-delivery-attempt
        headers. Retries and disabling: ordinary transient delivery failures use stable jitter between half and the
        existing 60, 120, 240, 480, 960, 1920 and 3600-second upper bounds (retry_policy.retry_horizon_seconds = 7380);
        on 408, 429, or 5xx, a valid Retry-After delta-seconds or HTTP-date replaces that one wait and is clamped to
        60–3600 seconds, while missing, malformed, past, or non-retryable-response hints use the ordinary schedule. The
        delivery still has eight attempts (retry_policy.max_attempts), and an eighth failure becomes dead_letter.

        Args:
            body: Webhook destination to create.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[CreateWebhookRequest | CreateWebhookRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=create_webhook_error_mapper,
            request_options=request_options,
        )

    async def create_webhook_verification_attempt(
        self,
        id_: int,
        body: CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksVerificationAttemptsResponse, CreateWebhookVerificationAttemptErrorBody]:
        """Additive asynchronous consent flow; the legacy POST /verify keeps its synchronous 200/422 behavior and retry
        policy. Commits one durable attempt and returns 202 without awaiting DNS or the receiver. Send the original
        verification_token. Optional Idempotency-Key replays the original admission response for the same endpoint/token
        identity; a changed request returns 422 and an in-flight matching key returns 409. Different keys for the same
        token revision recover the same attempt, including terminal attempts, without new receiver work. Poll status_url
        for current state; 202 is admission, not activation. A supervised worker sends the existing signed
        webhook.verification body with an additional verification_attempt_id and x-0xinsider-verification-attempt
        header, stable across at-least-once retries. Verify the timestamp/raw-body HMAC and answer 2xx. DNS is
        public-address-pinned; redirects and proxies are refused and response bodies are not read.
        Timeout/transport/429/5xx failures retry at most 4 attempts, with 5/15/45-second waits, until the earlier token
        deadline or 15-minute horizon. Other receiver statuses and URL/security refusals are terminal. Activation
        requires current owner eligibility, endpoint/token/URL/signing identity, unexpired attempt/token and valid
        lease. Configuration changes or disable/delete cancel obsolete work. Terminal ciphertext is erased; status
        exposes no token, signing secret, address or receiver body. History is available for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Original verification token; never use the signing secret here.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/verification-attempts"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksVerificationAttemptsResponse],
            error_mapper=create_webhook_verification_attempt_error_mapper,
            request_options=request_options,
        )

    async def delete_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, DeleteWebhookErrorBody]:
        """Soft-deletes a webhook destination owned by the authenticated API key user. Existing delivery audit rows
        remain retained.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/v1/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    async def get_webhook(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, GetWebhookErrorBody]:
        """Returns one webhook destination owned by the authenticated API key user.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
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
            url_template=self._server.default("/api/v1/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=get_webhook_error_mapper,
            request_options=request_options,
        )

    async def get_webhook_verification_attempt(
        self,
        id_: int,
        attempt_id: UUID,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksVerificationAttemptsResponse, GetWebhookVerificationAttemptErrorBody]:
        """Fresh primary-database status for one attempt owned by the authenticated account and webhook. queued/running
        means consent is pending; only verified activates the unchanged endpoint after receiver 2xx.
        failed/cancelled/expired are terminal. Polling never issues a challenge or restarts work. At expiry the read
        reports expired immediately, even before the worker persists expiry. A missing, deleted or cross-owner
        endpoint/attempt returns 404. Outcomes and actual HTTP status are sanitized; no token, ciphertext, signing
        secret, destination address or receiver response body is returned. Terminal history is retained for 7 days.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            attempt_id: Verification attempt UUID returned by admission. Must belong to this webhook and account.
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
            url_template=self._server.default("/api/v1/webhooks/{id}/verification-attempts/{attempt_id}"),
            path_params=[param[int]("id", id_), param[UUID]("attempt_id", attempt_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksVerificationAttemptsResponse],
            error_mapper=get_webhook_verification_attempt_error_mapper,
            request_options=request_options,
        )

    async def list_webhook_deliveries(
        self,
        id_: int,
        *,
        cursor: str | None = None,
        limit: int | None = 20,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]:
        """Recent delivery attempts for one webhook destination owned by the authenticated API key user, newest first,
        with opaque cursor pagination. Returns 404 (identical to an unknown id) when the endpoint is not owned by the
        caller, so a non-owner cannot tell an owned-but-empty log apart from someone else's endpoint. Delivery rows omit
        the request body and signing secret. next_attempt_at is when a pending or retry delivery is next attempted;
        retry_schedule_reason says whether the queue is following receiver_retry_after, transient_failure,
        permanent_or_auth_failure, manual_redelivery, or configuration_changed; both are null while an attempt is in
        flight and once the delivery is delivered or dead_letter. A delivery keeps the existing eight-attempt budget,
        endpoint failure budget, fairness limits, and ordinary 7380-second upper-bound schedule; see POST
        /api/v1/webhooks for the bounded Retry-After policy. Resend a dead_letter delivery with POST
        /api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            cursor: Opaque pagination cursor returned as next_cursor by a prior response. Omit to fetch the newest page.
            limit: Maximum delivery rows to return per page. Out-of-range values are clamped to 1..100.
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
            url_template=self._server.default("/api/v1/webhooks/{id}/deliveries"),
            path_params=[param[int]("id", id_)],
            query_params=[param[str | None]("cursor", cursor), param[int | None]("limit", limit)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksDeliveriesResponse],
            error_mapper=list_webhook_deliveries_error_mapper,
            request_options=request_options,
        )

    async def list_webhook_events(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksEventsResponse, ListWebhookEventsErrorBody]:
        """Self-describing catalog of every webhook event type: its description, data payload shape, and whether it is
        active (has a firing producer) or dormant (subscribable but not yet delivered; no event type is dormant today).
        The catalog is identical for every authenticated key and exposes no owner-scoped data. Pro-only event types
        (large_trades_inserted, whale_trades_inserted, wallet_grade_changed, suspicious_trade_flagged,
        insider_radar_flag_raised, sharp_money_flow_detected, smart_money_flow_detected) appear in the catalog but only
        deliver to API keys on an active Pro subscription. Export lifecycle event types (export_job_ready,
        export_job_failed, export_job_expired, export_job_cancelled) are owner-scoped to the API-key account that
        created the export and contain no download URL; use the authorized export status and download routes.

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
            url_template=self._server.default("/api/v1/webhooks/events"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksEventsResponse],
            error_mapper=list_webhook_events_error_mapper,
            request_options=request_options,
        )

    async def list_webhooks(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponse, ListWebhooksErrorBody]:
        """Returns webhook destinations owned by the authenticated API key user. Deleted endpoints are omitted; an
        endpoint paused with PATCH or disabled after consecutive failures is listed with status disabled. Subscribable
        event_types and their payload shapes are described by GET /api/v1/webhooks/events. Export lifecycle event types
        (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the
        API-key account that created the export and contain no download URL; use the authorized export status and
        download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro
        subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as
        the other three (each type carries its own LiveEventContract entry; they share the scope value). The other
        three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade),
        skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id,
        wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a
        trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id,
        net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window)
        fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and
        smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug,
        game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores,
        series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status,
        period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition
        exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal,
        changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is
        where to re-read the whole game after a gap.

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
            url_template=self._server.default("/api/v1/webhooks"),
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksResponse],
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )

    async def prepare_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WebhooksRotateSecretPrepareResponse, PrepareWebhookSecretErrorBody]:
        """Creates a pending signing secret while the current secret remains active. Deploy the returned one-time
        signing_secret to the receiver before calling activate. The response exposes secret_rotation.status=pending; an
        existing pending secret is returned again so a lost response can be recovered safely.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret/prepare"),
            path_params=[param[int]("id", id_)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksRotateSecretPrepareResponse],
            error_mapper=prepare_webhook_secret_error_mapper,
            request_options=request_options,
        )

    async def redeliver_webhook_delivery(
        self,
        id_: int,
        delivery_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksDeliveriesRedeliverResponse, RedeliverWebhookDeliveryErrorBody]:
        """Returns one dead_letter delivery to the delivery queue with a fresh attempt budget: status becomes pending,
        attempt_count resets to 0, and next_attempt_at is now, so the delivery worker claims it like any queued
        delivery, under the same per-owner and per-origin concurrency limits. Use it after a failed delivery exhausts
        its retries, or after re-enabling an endpoint whose queued deliveries were dead-lettered when it was disabled:
        PATCH /api/v1/webhooks/{id} {"enabled": true} resends nothing by itself. The resend is signed with the
        endpoint's current signing secret and sent to its current URL, and keeps the delivery's event_id and
        idempotency-key header, so a receiver that already processed the event can deduplicate it;
        x-0xinsider-delivery-attempt starts again at 1. last_response_status and last_error keep the previous failure
        until the next attempt records its own. Returns 409 when the delivery is already delivered or still queued
        (pending, retry, or processing), or when the endpoint would not receive it (disabled, not verified, or no longer
        subscribed to the delivery's event_type); error.message names the step that lets the same request succeed.
        Returns 404 for an endpoint or delivery the caller does not own, including a delivery removed by the seven-day
        retention of delivered and dead_letter history.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            delivery_id: Delivery id from GET /api/v1/webhooks/{id}/deliveries. It must belong to the webhook endpoint
                named by id.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver"),
            path_params=[param[int]("id", id_), param[int]("delivery_id", delivery_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksDeliveriesRedeliverResponse],
            error_mapper=redeliver_webhook_delivery_error_mapper,
            request_options=request_options,
        )

    async def retire_webhook_secret(
        self, id_: int, *, idempotency_key: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiV1WebhooksRotateSecretRetireResponse, RetireWebhookSecretErrorBody]:
        """Ends the one-hour dual-signature overlap and removes the previous signing secret from future delivery
        authorization. Call this after the receiver accepts the activated secret. The operation is idempotent and does
        not return signing_secret.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret/retire"),
            path_params=[param[int]("id", id_)],
            headers=[param[str | None]("Idempotency-Key", idempotency_key)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksRotateSecretRetireResponse],
            error_mapper=retire_webhook_secret_error_mapper,
            request_options=request_options,
        )

    async def rotate_webhook_secret(
        self,
        id_: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksRotateSecretResponse, RotateWebhookSecretErrorBody]:
        """Rotates the endpoint signing secret and returns the new signing_secret once in the response. Returns 409 with
        error.reason=webhook_delivery_in_progress while a live delivery freezes the current signing nonce; retry after
        it completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/webhooks/{id}/rotate-secret"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksRotateSecretResponse],
            error_mapper=rotate_webhook_secret_error_mapper,
            request_options=request_options,
        )

    async def update_webhook(
        self,
        id_: int,
        body: UpdateWebhookRequest | UpdateWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        idempotency_key: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, UpdateWebhookErrorBody]:
        """Updates name, HTTPS URL, event types, or enabled state. URL changes force pending_verification and return a
        new verification token; the new destination must answer 2xx to the signed webhook.verification challenge before
        deliveries resume. A URL change returns 409 with error.reason=webhook_delivery_in_progress while this
        destination has an active delivery; retry the same mutation after that request completes.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: Webhook fields to replace or preserve.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            idempotency_key: Optional safe-retry key. Reuse the same value only when retrying the exact same mutation
                request body; a different body returns 422 and an in-flight matching request returns 409.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/v1/webhooks/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("Idempotency-Key", idempotency_key),
            ],
            body=json_body[UpdateWebhookRequest | UpdateWebhookRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksResponseWithoutHasMore],
            error_mapper=update_webhook_error_mapper,
            request_options=request_options,
        )

    async def verify_webhook(
        self,
        id_: int,
        body: VerifyWebhookRequest | VerifyWebhookRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1WebhooksVerifyResponse, VerifyWebhookErrorBody]:
        """Activates a pending webhook destination. Two conditions must both hold: the one-time verification token
        matches and has not expired, AND the destination answers 2xx to a signed challenge this operation POSTs to the
        endpoint's stored url. The challenge body is {"type":"webhook.verification","token":"","webhook_id":}. It
        carries x-0xinsider-event-type: webhook.verification plus the same x-0xinsider-timestamp and
        x-0xinsider-signature headers a delivery carries, signed with that endpoint's signing_secret, so verify it
        exactly as you verify a delivery. Answer any 2xx within 10 seconds; the challenge response body is never read,
        and the challenge follows no redirects. A status outside 2xx, no answer within 10 seconds, or a url that does
        not resolve to a publicly routable address leaves status at pending_verification and returns 422. The token
        alone never activates an endpoint.

        Args:
            id_: Webhook endpoint id owned by the authenticated API key user.
            body: One-time verification token for the pending webhook.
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
            url_template=self._server.default("/api/v1/webhooks/{id}/verify"),
            path_params=[param[int]("id", id_)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[VerifyWebhookRequest | VerifyWebhookRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1WebhooksVerifyResponse],
            error_mapper=verify_webhook_error_mapper,
            request_options=request_options,
        )
