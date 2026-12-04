from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonCursorExpired(str, Enum):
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

    CURSOR_EXPIRED = "cursor_expired"
    UNKNOWN_ENDPOINT = "unknown_endpoint"
    PICK_NOT_RELEASED = "pick_not_released"
    TRADER_NOT_TRACKED = "trader_not_tracked"
    MARKET_OUT_OF_SCOPE = "market_out_of_scope"
    READ_MODEL_WARMING = "read_model_warming"
    DATABASE_UNAVAILABLE = "database_unavailable"
    REQUEST_ACCOUNTING_UNAVAILABLE = "request_accounting_unavailable"
    IDEMPOTENCY_IN_PROGRESS = "idempotency_in_progress"
    WEBHOOK_DELIVERY_IN_PROGRESS = "webhook_delivery_in_progress"
    WEBHOOK_SECRET_ROTATION_NOT_PREPARED = "webhook_secret_rotation_not_prepared"
    WEBHOOK_SECRET_ROTATION_OVERLAP_ACTIVE = "webhook_secret_rotation_overlap_active"
    SANDBOX_API_KEY = "sandbox_api_key"
    API_KEY_IN_QUERY = "api_key_in_query"
    SUBSCRIPTION_INACTIVE = "subscription_inactive"
    MONTHLY_QUOTA_EXCEEDED = "monthly_quota_exceeded"
    INVALID_QUERY = "invalid_query"
    UNKNOWN_QUERY_PARAMETER = "unknown_query_parameter"
    INVALID_PATH = "invalid_path"
    INVALID_BODY = "invalid_body"
    UNSUPPORTED_MEDIA_TYPE = "unsupported_media_type"
    PAYLOAD_TOO_LARGE = "payload_too_large"
    METHOD_NOT_ALLOWED = "method_not_allowed"
    IP_RATE_LIMITED = "ip_rate_limited"
    IP_THROTTLED = "ip_throttled"
    COLD_READ_LIMITED = "cold_read_limited"
    EXPORT_EXPIRED = "export_expired"
    FRESHNESS_CEILING_UNSATISFIED = "freshness_ceiling_unsatisfied"
    MAX_PLAN_REQUIRED = "max_plan_required"
    ENDPOINT_RETIRED = "endpoint_retired"

    __str__ = str.__str__


ReasonCursorExpiredOrStr: TypeAlias = Annotated[ReasonCursorExpired | str, open_enum_validator(ReasonCursorExpired)]
