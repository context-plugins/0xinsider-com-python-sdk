from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.code import CodeOrStr
from .enums.reason_cursor_expired import ReasonCursorExpiredOrStr
from .freshness_failure import FreshnessFailure, FreshnessFailureDict


class ApiErrorBody(SdkBaseModel):
    code: CodeOrStr
    """FROZEN: an existing value never changes meaning. request_timeout (408, #16146) was added the way
    insufficient_scope was: the handler did not answer inside the server's 30-second timeout. Retry-After and retry_at
    ride on it only for a safe method (GET, HEAD); a timed-out mutation may have completed, so check its state and reuse
    its Idempotency-Key."""

    message: str
    doc_url: Optional[str] = UNSET
    param: Optional[str] = UNSET
    retry_at: Optional[RFC3339DateTime] = UNSET
    """The recommended next retry instant (RFC3339). Present on every retryable error (reason=pick_not_released,
    code=rate_limited including reason=monthly_quota_exceeded, code=rate_limit_unavailable, reason=read_model_warming)
    and omitted otherwise. Always in the future. For pick_not_released, the recommendation is advisory and can change
    before a pick becomes available. Schedule the next request from the returned value instead of inferring a release
    schedule or polling. Prefer Retry-After for the duration because it is immune to client clock skew."""

    freshness: Optional[FreshnessFailure] = UNSET
    reason: Optional[ReasonCursorExpiredOrStr] = UNSET
    """ADDITIVE (#7209). The specific, actionable cause behind ``code``, when there is one more specific than the code
    itself. ``code`` keeps its published values, so existing clients are unaffected; new clients branch on ``reason``.
    Omitted when the code already says everything we know. pick_not_released: no Pick of the Day is published for the
    current product day; schedule one request against retry_at instead of polling. unknown_endpoint: the PATH is not a
    route on this API -- read GET /api/v1, do not retry. trader_not_tracked: the wallet is real and the URL is right,
    but the trader is not on the warm sync tier (the wallets we sync most often) -- stop asking for this wallet.
    market_out_of_scope (404 not_found, #27303): the market or event is real and the URL is right, but 0xinsider serves
    sports and esports markets only -- stop asking for this market; neither a retry nor another URL for it can succeed.
    cursor_expired: pagination went stale mid-walk -- re-request the first page and continue. read_model_warming: the
    requested endpoint cannot serve its read model yet; exact causes are endpoint-specific and can include a cold or
    contended refresh or a dependency that prevented refresh. database_unavailable: the API's database or its connection
    pool is temporarily unreachable (a connection-class failure, not a query fault); code stays rate_limit_unavailable,
    nothing is rate-limited, retry after Retry-After / retry_at. idempotency_in_progress: retain the exact
    Idempotency-Key and request body, then retry shortly. webhook_delivery_in_progress: retry the URL or signing-secret
    configuration change after the destination's active request completes. request_accounting_unavailable: accounting
    capacity is unavailable before the handler executes; retry after Retry-After / retry_at. sandbox_api_key: the
    credential is a sandbox key (oxi_sk_test_) from POST /api/v1/agents/register, which only the sandbox server accepts
    -- call the sandbox base URL with it, or get a live key or OAuth access token; do not retry it here.
    api_key_in_query: the key was sent as a ?token= query parameter, which no route reads because URLs land in logs and
    history; the key itself was not checked -- resend it as Authorization: Bearer. subscription_inactive: the key is
    valid but the account's Pro subscription has lapsed (402 subscription_required); permanent until a person
    reactivates at https://0xinsider.com/billing, which the message names -- stop retrying on a schedule and surface the
    link. The key owner is emailed once per lapse. monthly_quota_exceeded: the account has used the requests its plan
    includes for the UTC calendar month (429 rate_limited); retry_at and Retry-After name the first of next month, the
    only retry that can succeed, and the message names https://0xinsider.com/developers, where pay as you go for
    requests over the quota is turned on. The X-Monthly-Quota-Limit, X-Monthly-Quota-Remaining and X-Monthly-Quota-Reset
    headers on every authenticated response say how close the account is. invalid_query, invalid_path, invalid_body (400
    bad_request, #16146): a query parameter, a path segment or the JSON body did not parse or does not fit the route's
    schema, so no handler ran; param names the field when the parser named one (a query key, a path segment, a JSON path
    such as traders[0], or body); fix the request, never retry it as sent. unsupported_media_type (415 bad_request,
    param content-type): send the body with Content-Type: application/json. payload_too_large (413 bad_request, param
    body): the body is over 1048576 bytes. method_not_allowed (405 bad_request): the path is a route but not with this
    method; the Allow header names the methods it serves. ip_rate_limited (429 rate_limited, #16380): the per-address
    budget every caller behind one IP shares, counted before authentication, is spent; not the key's own window, and the
    RateLimit-* headers describe that bucket. ip_throttled (429 rate_limited): the address is in a cooldown after
    sustained over-limit traffic; Retry-After is minutes to days, and a request before it does not shorten the cooldown.
    cold_read_limited (429 rate_limited, #28752): the account has used its share of cold reads on GET
    /api/v1/market/{condition_id}/holders, requests for a market whose roster is not cached, each of which walks
    Polymarket (6 a minute, in bursts of up to 400); not the per-minute window, so a cached market still answers, and
    the next cold read is admitted at Retry-After. max_plan_required (403 forbidden, #23085): the key is valid and its
    account is on Pro, but the route is part of Max (GET /api/v1/edge-hunter); every Pro route keeps working with the
    same key, so do not disable it. The message names https://0xinsider.com/pricing, where the account upgrades; a retry
    never clears it. endpoint_retired (410): this legacy sports endpoint no longer serves data. Migrate to GET
    /api/v1/edge-hunter; retrying the retired path cannot succeed."""


class ApiErrorBodyDict(TypedDict):
    code: CodeOrStr
    message: str
    doc_url: NotRequired[str]
    param: NotRequired[str]
    retry_at: NotRequired[RFC3339DateTime]
    freshness: NotRequired[FreshnessFailureDict]
    reason: NotRequired[ReasonCursorExpiredOrStr]
