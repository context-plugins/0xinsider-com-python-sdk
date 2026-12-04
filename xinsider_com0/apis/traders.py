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
    RFC3339DateTime,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    async_text_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    text_decoder,
    unwrap,
)
from ..errors.batch_get_traders_error import BatchGetTradersErrorBody, batch_get_traders_error_mapper
from ..errors.cancel_trader_export_error import CancelTraderExportErrorBody, cancel_trader_export_error_mapper
from ..errors.cancel_whale_dataset_error import CancelWhaleDatasetErrorBody, cancel_whale_dataset_error_mapper
from ..errors.download_trader_export_error import DownloadTraderExportErrorBody, download_trader_export_error_mapper
from ..errors.download_whale_dataset_error import DownloadWhaleDatasetErrorBody, download_whale_dataset_error_mapper
from ..errors.get_position_timeline_by_id_error import (
    GetPositionTimelineByIdErrorBody,
    get_position_timeline_by_id_error_mapper,
)
from ..errors.get_position_timeline_error import GetPositionTimelineErrorBody, get_position_timeline_error_mapper
from ..errors.get_trader_category_records_error import (
    GetTraderCategoryRecordsErrorBody,
    get_trader_category_records_error_mapper,
)
from ..errors.get_trader_context_error import GetTraderContextErrorBody, get_trader_context_error_mapper
from ..errors.get_trader_context_markdown_error import (
    GetTraderContextMarkdownErrorBody,
    get_trader_context_markdown_error_mapper,
)
from ..errors.get_trader_error import GetTraderErrorBody, get_trader_error_mapper
from ..errors.get_trader_export_snapshot_error import (
    GetTraderExportSnapshotErrorBody,
    get_trader_export_snapshot_error_mapper,
)
from ..errors.get_trader_export_status_error import (
    GetTraderExportStatusErrorBody,
    get_trader_export_status_error_mapper,
)
from ..errors.get_trader_grade_at_error import GetTraderGradeAtErrorBody, get_trader_grade_at_error_mapper
from ..errors.get_trader_pnl_error import GetTraderPnlErrorBody, get_trader_pnl_error_mapper
from ..errors.get_whale_dataset_status_error import (
    GetWhaleDatasetStatusErrorBody,
    get_whale_dataset_status_error_mapper,
)
from ..errors.submit_trader_export_error import SubmitTraderExportErrorBody, submit_trader_export_error_mapper
from ..errors.submit_whale_dataset_error import SubmitWhaleDatasetErrorBody, submit_whale_dataset_error_mapper
from ..models.api_v1_datasets_whale_trades_request import (
    ApiV1DatasetsWhaleTradesRequest,
    ApiV1DatasetsWhaleTradesRequestDict,
)
from ..models.api_v1_trader_categories_response import ApiV1TraderCategoriesResponse
from ..models.api_v1_trader_context_response import ApiV1TraderContextResponse
from ..models.api_v1_trader_export_response import ApiV1TraderExportResponse
from ..models.api_v1_trader_grade_at_response import ApiV1TraderGradeAtResponse
from ..models.api_v1_trader_pnl_response import ApiV1TraderPnlResponse
from ..models.api_v1_trader_position_timeline_response import ApiV1TraderPositionTimelineResponse
from ..models.api_v1_trader_response import ApiV1TraderResponse
from ..models.api_v1_traders_batch_request import ApiV1TradersBatchRequest, ApiV1TradersBatchRequestDict
from ..models.api_v1_traders_batch_response import ApiV1TradersBatchResponse
from ..models.api_v1_traders_position_timeline_response import ApiV1TradersPositionTimelineResponse
from ..models.enums.expand0_xinsider_com_traders_api import Expand0XinsiderComTradersApiOrStr
from ..models.enums.expand_variant_kiupkc import ExpandVariantKiupkcOrStr
from ..models.enums.format import Format, FormatOrStr
from ..models.enums.section import SectionOrStr
from ..models.enums.sections import SectionsOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..models.trader_export_job import TraderExportJob
from ..models.whale_dataset_job import WhaleDatasetJob
from ..server.server import Server


class Traders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TradersWithRawResponse(client, server, auth)

    def batch_get_traders(
        self,
        body: ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TradersBatchResponse:
        """Returns traders for 1-25 wallet addresses or known usernames. Results preserve request order, duplicate
        inputs return duplicate rows, and each item is charged one batch item unit before execution. A wallet address
        this API does not track yet returns data with sync_status "unknown", matching the single trader endpoint. A
        username, trd_ id or numeric trader id that resolves to no trader is a per-item not_found error with error.param
        "traders", never an ok row keyed on the input.

        Args:
            body: Batch trader lookup request. Supply 1-25 wallet addresses, usernames, trd_-prefixed IDs, or integer
                trader IDs. Optional expand flags apply to every item.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ordered batch trader results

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
                error.reason is unsupported_media_type and error.param is content-type. Account is locked Rate limit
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
            self._with_raw_response.batch_get_traders(
                body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def cancel_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TraderExportJob:
        """Cancels a submitted export and returns the job resource, the same shape the status route returns. A queued
        job reads cancelled at once and no worker will start it. A running job reads cancel_requested until the worker
        reaches its next safe point, then cancelled: the worker checks every 5 seconds while it reads the snapshot and
        between upload parts, and once more at the last point before the file is published; a storage request already in
        flight finishes first (each is bounded at 120 seconds), and a partial upload is discarded. If the worker itself
        stops first, the job reads cancelled as that worker shuts down for a deploy, and otherwise within a minute of
        its 30-minute lease lapsing. A job a cancel can no longer reach is returned unchanged with 200: once its upload
        is being completed it finishes as ready (or reconcile_required, then ready or failed), and ready, failed,
        expired and cancelled jobs are terminal. A cancel never deletes a ready file; compare status before and after.
        Repeating the request is safe: it converges on the same state and never repeats a transition, so a client that
        lost the answer can send it again or read the status route. While terminal is false, poll the status route after
        poll_after_s. Quota is unchanged: the submit's reservation keeps counting toward the per-user daily and
        per-address hourly export caps for its full window, as a failed export's does, and a job its owner asked to
        cancel is never reused by a later submit, which reserves a new job. Webhook endpoints subscribed to
        export_job_cancelled receive it when the job reaches cancelled. An unknown job id, or a job owned by another
        account or submitted for another trader, answers 404 exactly as the status route does.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The job after the cancel: cancelled, cancel_requested, or unchanged when a cancel can no longer reach it.

        Raises:
            ApiError: Invalid request parameter: job_id missing or not an integer, or a malformed trader path. Missing
                or invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied Resource not found The handler did not answer inside the server's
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
            self._with_raw_response.cancel_trader_export(
                address, job_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def cancel_whale_dataset(
        self, job_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> WhaleDatasetJob:
        """Cancel queued jobs immediately and request running jobs stop at their next safe point. Repeating cancel
        converges on the current state; cancellation after the completion fence leaves the artifact ready. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Owner-scoped dataset lifecycle and immutable manifest when ready.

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
        return unwrap(self._with_raw_response.cancel_whale_dataset(job_id, request_options=request_options))

    def download_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Redirects (302) to a presigned URL lasting at most one hour and no later than the job's expires_at for the
        finished export file while the job status is 'ready' and expires_at has not passed. The file is gzip-compressed
        and served with the format's Content-Type (application/json, application/x-ndjson, or text/csv). Returns 400
        while the job is queued, running, cancel_requested or reconciling (poll the status route first) and for a failed
        or cancelled job (submit a new export); returns 410 with error.code not_found and error.reason export_expired
        once the retention window has passed, less than one whole second remains when signing, or the file has been
        retired, so the redirect never points at a file that is gone.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The export's retention window has passed, less than one whole second remains when
                signing, or its file has been retired. error.code is not_found, error.reason is export_expired,
                error.message names expired_at. Submit a new export; polling or retrying the download cannot succeed.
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
            self._with_raw_response.download_trader_export(
                address, job_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def download_whale_dataset(self, job_id: int, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Download only a ready artifact; status handles failure and cancellation. Retired artifacts return 410 at
        serving time. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota
        and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker
        attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale
        alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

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
                the per-process outage cooldown The export's retention window has passed and its file is retired.
                error.code is not_found, error.reason is export_expired, error.message names expired_at. Submit a new
                export; polling or retrying the download cannot succeed. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(self._with_raw_response.download_whale_dataset(job_id, request_options=request_options))

    def get_position_timeline(
        self,
        address: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderPositionTimelineResponse:
        """Returns stored Polymarket fills for one tracked trader in one market, newest first, with outcome-specific
        running_amount and running_avg_price including earlier stored fills before pagination. Stored fills start
        2026-07-17; the timeline returns no fill before that date. The {address} segment accepts the same identity
        shapes as the plural alias: wallet, username, trd_-prefixed trader id, bare integer traders.id, or @username,
        resolved with precedence @username -> wallet -> trd_ -> integer -> username. A leading @ resolves the rest as a
        username only, which is how to reach an all-digit username that the integer rule reads as an id. Only warm-tier
        traders, the wallets we sync most often, are served; others return 404. The cumulative buy-weighted fill average
        is unchanged by sells. Split, merge, redemption and neg-risk activity are excluded; totals are not complete
        holdings or provider current-position avgPrice. Cursor-paginated; values stay stable across page sizes/cursors
        for unchanged source history.

        Args:
            address: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames); wallet matching is case-insensitive.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Position timeline page

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found. On this route a
                404 has THREE distinct causes; branch on error.reason. (1) error.reason="trader_not_tracked": the wallet
                is real and the URL is right, but the trader is not on the warm sync tier (the wallets we sync most
                often), so we capture no timeline for them. This is TERMINAL -- there is no Retry-After and no
                error.retry_at, because neither retrying nor re-spelling the path will ever succeed. Stop requesting
                this wallet. (2) no error.reason: the trader id or address does not resolve at all. Both carry
                error.code="not_found" (a FROZEN contract value), so error.reason is the discriminator -- and since this
                endpoint has singular and plural path spellings, "I used the wrong URL" is a plausible enough wrong
                guess that the distinction is worth branching on. (3) error.reason="market_out_of_scope" (#27311):
                condition_id names a market outside sports and esports, which 0xinsider serves exclusively. This is
                terminal too: stop requesting this market. The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
            self._with_raw_response.get_position_timeline(
                address,
                condition_id,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_position_timeline_by_id(
        self,
        trader: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TradersPositionTimelineResponse:
        """Unified trader-timeline route (#4975). {trader} accepts all five identity shapes - 0x... wallet, username,
        trd_-prefixed trader id, bare integer id, and @username (a username lookup only, for all-digit usernames) -
        resolved by the single shared trader-identity resolver. Returns stored Polymarket fills for one tracked trader
        in one market, newest first, with server-computed running_amount and running_avg_price. Stored fills start
        2026-07-17; the timeline returns no fill before that date. Only warm-tier traders, the wallets we sync most
        often, are tracked; other traders return 404. Response payload matches the singular GET
        /api/v1/trader/{address}/position-timeline route for the same (trader, market), except for the per-request
        meta.request_id. The prior integer-id-only variant is preserved: the same path now accepts every identity shape.

        Args:
            trader: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames). Unknown identities return 404.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Position timeline page

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found. On this route a
                404 has THREE distinct causes; branch on error.reason. (1) error.reason="trader_not_tracked": the wallet
                is real and the URL is right, but the trader is not on the warm sync tier (the wallets we sync most
                often), so we capture no timeline for them. This is TERMINAL -- there is no Retry-After and no
                error.retry_at, because neither retrying nor re-spelling the path will ever succeed. Stop requesting
                this wallet. (2) no error.reason: the trader id or address does not resolve at all. Both carry
                error.code="not_found" (a FROZEN contract value), so error.reason is the discriminator -- and since this
                endpoint has singular and plural path spellings, "I used the wrong URL" is a plausible enough wrong
                guess that the distinction is worth branching on. (3) error.reason="market_out_of_scope" (#27311):
                condition_id names a market outside sports and esports, which 0xinsider serves exclusively. This is
                terminal too: stop requesting this market. The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
            self._with_raw_response.get_position_timeline_by_id(
                trader,
                condition_id,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_trader(
        self,
        address: str,
        *,
        expand: list[Expand0XinsiderComTradersApiOrStr] | None = None,
        expand_query: list[ExpandVariantKiupkcOrStr] | None = None,
        max_age_s: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderResponse:
        """Returns a trader's grade (S through F), P&L, win rate, and optional strategy/category data. The path accepts
        either an Ethereum wallet address, a known trader username, or a trd_-prefixed trader ID emitted by this API. A
        wallet address this API does not track yet returns 200 with sync_status "unknown" instead of 404, so it can be
        polled. A value that is not a wallet address and matches no username or trader ID this API knows returns 404
        not_found with error.param address; it is never echoed back as a trader address. The additive
        ``stats.exact.total_volume`` field carries a decimal string with unit, scale and basis metadata; parse it with
        decimal-safe arithmetic and keep the numeric twin for display. P&L and stats cover sports and esports markets
        only (#29830): ``pnl.in_scope`` (#27311) is the wallet's sports and esports record, the P&L the 0xinsider
        profile headlines, and ``stats`` counts the same markets. The wallet-wide ``pnl.total``, ``pnl.net_total``,
        ``pnl.realized``, ``pnl.exact``, ``pnl.correction`` and ``stats.daily_win_rate`` are deprecated and never sent
        since 2026-10-27; ``pnl.unrealized`` stays wallet-wide.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            expand: Backward-compatible alias for expand. Repeatable: strategy, categories, trust. quant_metrics is
                accepted and returns nothing since 2026-10-27.
            expand_query: Include heavy fields and trust metadata. Repeatable: strategy, categories, trust.
                quant_metrics is accepted and returns nothing since 2026-10-27.
            max_age_s: Opt into a whole-response freshness ceiling in seconds. The server returns 200 only when
                data_quality.status is fresh and data_quality.as_of is no older than this value; otherwise it returns
                409 with error.reason=freshness_ceiling_unsatisfied. No refresh or alternate read is attempted.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader profile

        Raises:
            ApiError: The opt-in max_age_s ceiling could not be met. error.reason is freshness_ceiling_unsatisfied;
                error.freshness carries the requested ceiling, the measured age when available, the stored as_of clock,
                and data_quality_status. No refresh or alternate read is attempted. Invalid request parameter Missing or
                invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The address value names no trader: it is not a wallet address, and no
                username or trader ID this API knows matches it. error.code is not_found and error.param is address. A
                wallet address 0xinsider does not track yet is not an error; it returns 200 with sync_status "unknown".
                The handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET
                and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because
                the request may have completed on the server: check its state before repeating it, and reuse its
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
            self._with_raw_response.get_trader(
                address,
                expand=expand,
                expand_query=expand_query,
                max_age_s=max_age_s,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_trader_category_records(
        self,
        address: str,
        *,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderCategoriesResponse:
        """Returns one wallet's win record in every canonical category it has a settled market in: wins, decided (wins
        plus losses) and the rate, per category, busiest category first. These are the same counts the Pick of the Day
        holder chips carry. The Esports record also carries games: the wallet's record in each esports title it has a
        settled market in (LoL, CS2, Dota 2, Valorant, ...), the same per-game record the holder chips and GET
        /api/v1/market/{condition_id}/holders name in category_win_rate_game, with the same counts, floor and status
        rule; the Esports row itself stays the whole bucket, which is what a chip falls back to when a game record is
        thin. The basis is every settled market at any position size, which is NOT the basis of category_strengths on
        GET /api/v1/trader/{address}?expand=categories: that breakdown keeps the 20 USD notional floor and the
        entry-price rule its ranks depend on, so the two legitimately differ, in both directions. Measured on production
        2026-09-22 over the 122,497 wallet-category pairs with at least 20 decided markets on both bases: the floored
        rate was higher in 56.5% of pairs, lower in 34.5% and equal in 9.0%, median +0.6 points, p10 -4.6, p90 +9.8, and
        14.0% of pairs differ by 10 points or more. Neither rate corrects the other. The difference is not only small
        positions: on a 1-in-250 wallet sample the same day, admitted markets won 56.6% while markets dropped by the
        notional floor alone won 45.2% and markets dropped by the entry-price rule alone won 48.7%. The two tables also
        run on different clocks, this one rebuilt daily and that breakdown updated incrementally, so a same-day read can
        differ on timing alone. A category or game with fewer than min_decided_for_win_rate decided markets keeps its
        counts and returns win_rate null with status not_enough_data, so a caller can apply its own sample rule. A
        category the wallet has no settled market in is omitted entirely, and so is a game: an absent entry means no
        record, never a 0% record. A resolved trader with no settled market returns an empty records array (HTTP 200);
        an unknown address returns 404. Sports and esports only (#27311): records cover sports and esports categories
        only, so a wallet whose settled markets are all elsewhere returns an empty records array.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            category: Filter to one canonical category, matched through the same rollup every other category surface
                uses: soccer, EPL and champions league all reach Soccer, every esports label folds into Esports, and
                football is AMERICAN football and reaches Football. A filter that reaches Esports returns the Esports
                record with all of its games; a game is not a filter of its own, so ask for esports and read games. A
                sports or esports category the wallet has no record in answers 200 with an empty records array, never
                404. Sports and esports only (#27311): a category outside them, or a value that reaches no category,
                returns 400 bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader category win records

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
            self._with_raw_response.get_trader_category_records(
                address,
                category=category,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_trader_context(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderContextResponse:
        """Returns a single structured context object for one trader: the full trader profile (same shape as GET
        /api/v1/trader/{address}) plus a position_summary (sync coverage and realized/unrealized P&L rollups, with an
        as_of open-position freshness clock), the data_as_of freshness timestamp (the open-position data's latest
        /positions snapshot, else last completed sync; the snapshot advances only open positions, so resolved counts and
        win rate still date to the last full sync; native realized P&L follows its accounting snapshot), and a
        freshness_note describing the point-in-time snapshot semantics. The path accepts an Ethereum wallet address
        (0x...), a known trader username, or a trd_-prefixed trader ID emitted by this API. position_summary is omitted
        when the trader is not in the local database or native net economics is unavailable; realized fields remain
        numeric when present; a wallet address this API does not track yet returns 200 with sync_status 'unknown' on the
        nested trader (no 404), while a value that is not a wallet address and matches no username or trader ID this API
        knows returns 404 not_found with error.param address. Append .md to the path for the Markdown rendering.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader context

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The address value names no
                trader: it is not a wallet address, and no username or trader ID this API knows matches it. error.code
                is not_found and error.param is address. A wallet address 0xinsider does not track yet is not an error;
                it returns 200 with sync_status "unknown". The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable, with two causes;
                branch on error.reason. (1) error.reason=read_model_warming: the position_summary read ran past its time
                budget twice on database pages that were not cached (it reads every position row the wallet has, so a
                wallet with a long history is the usual case). The pages those reads reached stay cached, so a retry
                after Retry-After (2 s) normally succeeds. The context is never served without its position_summary for
                this reason, and a partial breakdown is never served. (2) no error.reason: the Redis-backed
                authenticated rate limiter is unavailable and the middleware failed closed; Retry-After is the
                per-process outage cooldown. Both carry error.code=rate_limit_unavailable. ``error`` is ``ApiErrorModel
                | RawError``."""
        return unwrap(
            self._with_raw_response.get_trader_context(
                address,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_trader_context_markdown(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Returns a single human- and LLM-readable Markdown briefing for one trader: identity, grade, P&L, position
        coverage, and freshness. The path accepts an Ethereum wallet address (0x...), a known trader username, or a
        trd_-prefixed trader ID emitted by this API. A wallet address this API does not track yet still returns 200 with
        a degraded 'not yet synced' document (no 404). A value that is not a wallet address and matches no username or
        trader ID this API knows returns 404 not_found with error.param address, as the JSON error envelope. The
        Markdown variant does not emit an ETag and does not support conditional requests; use the JSON variant (drop the
        .md suffix) for ETag/If-None-Match handling.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader context document (Markdown)

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The address value names no
                trader: it is not a wallet address, and no username or trader ID this API knows matches it. error.code
                is not_found and error.param is address. A wallet address 0xinsider does not track yet is not an error;
                it returns 200 with sync_status "unknown". The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable, with two causes;
                branch on error.reason. (1) error.reason=read_model_warming: the position_summary read ran past its time
                budget twice on database pages that were not cached (it reads every position row the wallet has, so a
                wallet with a long history is the usual case). The pages those reads reached stay cached, so a retry
                after Retry-After (2 s) normally succeeds. The context is never served without its position_summary for
                this reason, and a partial breakdown is never served. (2) no error.reason: the Redis-backed
                authenticated rate limiter is unavailable and the middleware failed closed; Retry-After is the
                per-process outage cooldown. Both carry error.code=rate_limit_unavailable. ``error`` is ``ApiErrorModel
                | RawError``."""
        return unwrap(
            self._with_raw_response.get_trader_context_markdown(
                address, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_trader_export_snapshot(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderExportResponse:
        """Returns export source-range, completeness, volume reconciliation, row-count estimate, and large-export policy
        for one trader. To download the full dataset programmatically, POST to this same path to submit an async export
        job (json | ndjson | csv), then poll the status route and follow the download route once ready.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API. Bare integer database IDs are not accepted.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader export snapshot metadata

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
            self._with_raw_response.get_trader_export_snapshot(
                address, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_trader_export_status(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TraderExportJob:
        """Returns the job resource for a submitted export: status (queued | running | cancel_requested |
        reconcile_required | ready | failed | expired | cancelled), terminal, next_action and poll_after_s, the
        lifecycle timestamps, the retention window (expires_at) and, once the file is written, data_as_of and the
        artifact identity. A ready job past expires_at reads expired; a queued, running or reconciling job past
        expires_at reads failed. Work stops at retention safe points; completion and reconciliation cannot publish ready
        after expiry. The failure event carries failure_reason expired_before_completion and next_action resubmit;
        delivery never extends retention. A running job its owner cancelled reads cancel_requested until the worker
        stops, then cancelled. failed, cancelled and expired jobs stay readable for 48 hours, then 404.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Export job state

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
            self._with_raw_response.get_trader_export_status(
                address, job_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_trader_grade_at(
        self,
        address: str,
        as_of: RFC3339DateTime,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderGradeAtResponse:
        """Reads one trader's recorded grade at as_of from prospective visibility evidence. Before the first recorded
        observation, after deletion, or during a grade-transition gap, status is unknown and grade is null; a recorded
        ungraded trader instead has status ungraded. available_from is the first proven observation for this trader, not
        a claim that earlier grades can be reconstructed. observed_at is when the grade writer began the transition and
        published_by is the later confirmation that the row was committed, not an exact commit time. Older observations
        have null model_version, model_build_sha and source_observed_by; do not substitute a current grade or a dated
        ranking row. The requested event time, publication bounds and model provenance are separate. Use a grade only
        when status is graded. This is additive; the current-grade trader and leaderboard operations do not change.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            as_of: RFC3339 instant whose historically visible grade is requested. Future instants are refused. Send the
                trade or decision time, not the ranking date.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Grade visibility at the requested instant, including explicit unknown coverage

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
            self._with_raw_response.get_trader_grade_at(
                address,
                as_of,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    def get_trader_pnl(
        self,
        address: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        sections: list[SectionOrStr] | None = None,
        sections_query: list[SectionsOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1TraderPnlResponse:
        """Returns a trader's sports and esports daily P&L time series and pre-derived stats: entries (daily realized
        P&L and its running sum), period stats (all/90d/30d/7d), monthly aggregation, per-year totals, the drawdown
        series, series_status, and realized, which reconciles the days with the wallet's Sports P&L
        (pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}): the days plus realized.undated_pnl equal it. A
        day's daily_change is the realized P&L of the wallet's sports and esports markets dated to that UTC day, the
        resolution day for a settled market, else the last trade day. series_status pending means the series is not
        computed yet; its empty sections never mean zero. A resolved trader with no sports or esports day returns an
        empty structured object (HTTP 200), as does a wallet that traded no sports or esports market (series_status
        ready, realized null, freshness_at its last completed sync; since 2026-10-29, #30589, #30657) or that trades
        only combos and holds no single sports or esports market (the same; since 2026-10-29, #30637); an unknown
        address returns 404. Optional from/to and sections bound what comes back: from/to clip the two daily series
        (entries, drawdown) to an inclusive UTC date window, and sections names which of the five sections the body
        carries. A request that sends none of the three receives the whole object and no data.view. A body built with
        any of them carries data.view, which names the bounds, the sections applied, the size of the full series and the
        last daily point before the window; a section the request excluded is absent from data, not null or empty.
        stats, monthly and year_totals keep their full-period definitions whatever the window says, so an economic value
        never changes meaning because a chart asked for seven days.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            from_: Inclusive UTC calendar-date lower bound in YYYY-MM-DD form for the daily series (entries and
                drawdown). Omit for the whole stored history. A value that is not a calendar date, or a from later than
                to, returns 400 bad_request with error.param from. Does not change stats, monthly or year_totals, which
                stay defined over the full history.
            to: Inclusive UTC calendar-date upper bound in YYYY-MM-DD form for the daily series (entries and drawdown).
                Omit for the whole stored history. A value that is not a calendar date returns 400 bad_request with
                error.param to. Does not change stats, monthly or year_totals.
            sections: Which sections of the object to return. Repeatable and comma-separated: entries, stats, monthly,
                year_totals, drawdown. Omit it, or send it empty, for all five. A section left out is absent from data.
                An unrecognized name returns 400 bad_request with error.param sections rather than being ignored, so a
                typo cannot look like a successful request that silently dropped the section you came for.
            sections_query: Backward-compatible bracket alias for sections, for clients that emit array keys. Repeatable
                and comma-separated: entries, stats, monthly, year_totals, drawdown.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader P&L object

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
            self._with_raw_response.get_trader_pnl(
                address,
                from_=from_,
                to=to,
                sections=sections,
                sections_query=sections_query,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    def get_whale_dataset_status(
        self, job_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> WhaleDatasetJob:
        """Read queued, running, cancel_requested, ready, failed, reconcile_required, expired or cancelled. Poll only
        while next_action is poll, after poll_after_s. Ready manifests contain count, content and compressed SHA-256,
        schema, filters, source, horizon, expiry and replay continuation. Deltas do not retain the finite time filter
        and can repeat rows; deduplicate by wt_ ID (payload.whale_alert_id when not expanded). This is an insertion
        feed, not update/delete CDC. Paid export scope; jobs are private to the credential owner. Shares the 20/day
        owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota.
        Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage
        is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Owner-scoped dataset lifecycle and immutable manifest when ready.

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
        return unwrap(self._with_raw_response.get_whale_dataset_status(job_id, request_options=request_options))

    def submit_trader_export(
        self,
        address: str,
        *,
        format_: FormatOrStr | None = Format.JSON,
        fresh: bool | None = False,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TraderExportJob:
        """Queues an async export of the trader's full dataset in the requested format (json default, ndjson, or csv)
        and returns the job resource. Poll the status route at poll_after_s until terminal is true, then follow the
        download route while status is 'ready' (until expires_at, 24 hours from submit). Reuse: without fresh=true, a
        live job for the same trader and format inside its retention window (queued, running, reconcile_required or
        ready) is returned with 200 instead of a new one, except a job its owner asked to cancel, which is never reused;
        its data_as_of says what its file is a snapshot of. With fresh=true only a queued job (which has not started
        reading) is reused; a running, reconciling or ready job is left alone and a new job is reserved, which consumes
        quota like any new job. Both decisions run under one per-account lock, so two concurrent submits cannot both
        reserve when one would have reused the other. Quotas are the per-user daily and per-address hourly export caps,
        keyed on the API key owner so an API key never widens its owner's quota. New full exports select one database
        read generation before delivery. JSON and NDJSON add export_metadata.generation (id, selected_at,
        consistency=repeatable_read, source_watermarks for positions, native P&L, categories and all matching trades),
        position_generation, provider_observations (provider values and observation/revision metadata),
        category_data_as_of, pnl_date_from/to, pnl_rows, pnl_row_limit (3650), markets_rows, markets_row_limit (50000),
        summary_basis and trades_basis. Summary counts cover all stored markets; the markets section retains its
        existing latest-activity 50000-row limit and P&L its earliest-3650-days limit. These are database consistency
        and section coverage facts, not a claim that providers observed every section simultaneously. CSV appends
        export_generation, export_selected_at and export_consistency columns. Downloaded objects also expose
        x-amz-meta-export-generation, x-amz-meta-export-selected-at, x-amz-meta-export-consistency,
        x-amz-meta-export-trades and x-amz-meta-export-provenance headers, including empty CSV files. Historical
        artifacts remain unchanged. Select CSV columns by name; JSON/NDJSON readers may ignore the additive fields. A
        read exceeding 600 seconds or an uncompressed artifact exceeding 2 GiB fails without publishing a partial file.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            format_: Output serialization. json = full envelope document (default); ndjson = full envelope as line 1
                then one trade object per line; csv = flat trades rows only.
            fresh: true: do not reuse a finished, running or reconciling job; only a queued job is reused, so the file
                is a snapshot read after this submit. Consumes quota when nothing is queued. Default false.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A live job for this trader and format inside its retention window already exists and was reused; read its
            data_as_of and expires_at.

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
            self._with_raw_response.submit_trader_export(
                address,
                format_=format_,
                fresh=fresh,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    def submit_whale_dataset(
        self,
        body: ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> WhaleDatasetJob:
        """Extract at most 1,000,000 rows and 256 MiB uncompressed; exceeding either bound fails the job and publishes
        no partial file. Window and filters freeze on admission; rows and source facts freeze on one worker database
        snapshot. NDJSON uses exact decimal strings, with no current grade or market enrichment. The manifest checkpoint
        includes already committed arrivals after to plus later/open writers, with intentional overlap. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.
        Sports and esports markets only (#27430): trades on any other market are left out of the file, and a
        condition_id naming such a market returns 404 not_found with error.reason market_out_of_scope before any job is
        reserved.

        Args:
            body: Finite past [from, to) window up to 31 days, with optional stable source filters. Identical live
                normalized requests reuse their job without another reservation. A failed or expired job can be
                resubmitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Owner-scoped dataset lifecycle and immutable manifest when ready.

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
        return unwrap(self._with_raw_response.submit_whale_dataset(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TradersWithRawResponse:
        return self._with_raw_response


class AsyncTraders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTradersWithRawResponse(client, server, auth)

    async def batch_get_traders(
        self,
        body: ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TradersBatchResponse:
        """Returns traders for 1-25 wallet addresses or known usernames. Results preserve request order, duplicate
        inputs return duplicate rows, and each item is charged one batch item unit before execution. A wallet address
        this API does not track yet returns data with sync_status "unknown", matching the single trader endpoint. A
        username, trd_ id or numeric trader id that resolves to no trader is a per-item not_found error with error.param
        "traders", never an ok row keyed on the input.

        Args:
            body: Batch trader lookup request. Supply 1-25 wallet addresses, usernames, trd_-prefixed IDs, or integer
                trader IDs. Optional expand flags apply to every item.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Ordered batch trader results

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
                error.reason is unsupported_media_type and error.param is content-type. Account is locked Rate limit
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
            await self._with_raw_response.batch_get_traders(
                body, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def cancel_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TraderExportJob:
        """Cancels a submitted export and returns the job resource, the same shape the status route returns. A queued
        job reads cancelled at once and no worker will start it. A running job reads cancel_requested until the worker
        reaches its next safe point, then cancelled: the worker checks every 5 seconds while it reads the snapshot and
        between upload parts, and once more at the last point before the file is published; a storage request already in
        flight finishes first (each is bounded at 120 seconds), and a partial upload is discarded. If the worker itself
        stops first, the job reads cancelled as that worker shuts down for a deploy, and otherwise within a minute of
        its 30-minute lease lapsing. A job a cancel can no longer reach is returned unchanged with 200: once its upload
        is being completed it finishes as ready (or reconcile_required, then ready or failed), and ready, failed,
        expired and cancelled jobs are terminal. A cancel never deletes a ready file; compare status before and after.
        Repeating the request is safe: it converges on the same state and never repeats a transition, so a client that
        lost the answer can send it again or read the status route. While terminal is false, poll the status route after
        poll_after_s. Quota is unchanged: the submit's reservation keeps counting toward the per-user daily and
        per-address hourly export caps for its full window, as a failed export's does, and a job its owner asked to
        cancel is never reused by a later submit, which reserves a new job. Webhook endpoints subscribed to
        export_job_cancelled receive it when the job reaches cancelled. An unknown job id, or a job owned by another
        account or submitted for another trader, answers 404 exactly as the status route does.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The job after the cancel: cancelled, cancel_requested, or unchanged when a cancel can no longer reach it.

        Raises:
            ApiError: Invalid request parameter: job_id missing or not an integer, or a malformed trader path. Missing
                or invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied Resource not found The handler did not answer inside the server's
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
            await self._with_raw_response.cancel_trader_export(
                address, job_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def cancel_whale_dataset(
        self, job_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WhaleDatasetJob:
        """Cancel queued jobs immediately and request running jobs stop at their next safe point. Repeating cancel
        converges on the current state; cancellation after the completion fence leaves the artifact ready. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Owner-scoped dataset lifecycle and immutable manifest when ready.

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
        return unwrap(await self._with_raw_response.cancel_whale_dataset(job_id, request_options=request_options))

    async def download_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Redirects (302) to a presigned URL lasting at most one hour and no later than the job's expires_at for the
        finished export file while the job status is 'ready' and expires_at has not passed. The file is gzip-compressed
        and served with the format's Content-Type (application/json, application/x-ndjson, or text/csv). Returns 400
        while the job is queued, running, cancel_requested or reconciling (poll the status route first) and for a failed
        or cancelled job (submit a new export); returns 410 with error.code not_found and error.reason export_expired
        once the retention window has passed, less than one whole second remains when signing, or the file has been
        retired, so the redirect never points at a file that is gone.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Resource not found The
                handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET and
                HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because the
                request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. The export's retention window has passed, less than one whole second remains when
                signing, or its file has been retired. error.code is not_found, error.reason is export_expired,
                error.message names expired_at. Submit a new export; polling or retrying the download cannot succeed.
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
            await self._with_raw_response.download_trader_export(
                address, job_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def download_whale_dataset(
        self, job_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Download only a ready artifact; status handles failure and cancellation. Retired artifacts return 410 at
        serving time. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota
        and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker
        attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale
        alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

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
                the per-process outage cooldown The export's retention window has passed and its file is retired.
                error.code is not_found, error.reason is export_expired, error.message names expired_at. Submit a new
                export; polling or retrying the download cannot succeed. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.download_whale_dataset(job_id, request_options=request_options))

    async def get_position_timeline(
        self,
        address: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderPositionTimelineResponse:
        """Returns stored Polymarket fills for one tracked trader in one market, newest first, with outcome-specific
        running_amount and running_avg_price including earlier stored fills before pagination. Stored fills start
        2026-07-17; the timeline returns no fill before that date. The {address} segment accepts the same identity
        shapes as the plural alias: wallet, username, trd_-prefixed trader id, bare integer traders.id, or @username,
        resolved with precedence @username -> wallet -> trd_ -> integer -> username. A leading @ resolves the rest as a
        username only, which is how to reach an all-digit username that the integer rule reads as an id. Only warm-tier
        traders, the wallets we sync most often, are served; others return 404. The cumulative buy-weighted fill average
        is unchanged by sells. Split, merge, redemption and neg-risk activity are excluded; totals are not complete
        holdings or provider current-position avgPrice. Cursor-paginated; values stay stable across page sizes/cursors
        for unchanged source history.

        Args:
            address: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames); wallet matching is case-insensitive.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Position timeline page

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found. On this route a
                404 has THREE distinct causes; branch on error.reason. (1) error.reason="trader_not_tracked": the wallet
                is real and the URL is right, but the trader is not on the warm sync tier (the wallets we sync most
                often), so we capture no timeline for them. This is TERMINAL -- there is no Retry-After and no
                error.retry_at, because neither retrying nor re-spelling the path will ever succeed. Stop requesting
                this wallet. (2) no error.reason: the trader id or address does not resolve at all. Both carry
                error.code="not_found" (a FROZEN contract value), so error.reason is the discriminator -- and since this
                endpoint has singular and plural path spellings, "I used the wrong URL" is a plausible enough wrong
                guess that the distinction is worth branching on. (3) error.reason="market_out_of_scope" (#27311):
                condition_id names a market outside sports and esports, which 0xinsider serves exclusively. This is
                terminal too: stop requesting this market. The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
            await self._with_raw_response.get_position_timeline(
                address,
                condition_id,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_position_timeline_by_id(
        self,
        trader: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TradersPositionTimelineResponse:
        """Unified trader-timeline route (#4975). {trader} accepts all five identity shapes - 0x... wallet, username,
        trd_-prefixed trader id, bare integer id, and @username (a username lookup only, for all-digit usernames) -
        resolved by the single shared trader-identity resolver. Returns stored Polymarket fills for one tracked trader
        in one market, newest first, with server-computed running_amount and running_avg_price. Stored fills start
        2026-07-17; the timeline returns no fill before that date. Only warm-tier traders, the wallets we sync most
        often, are tracked; other traders return 404. Response payload matches the singular GET
        /api/v1/trader/{address}/position-timeline route for the same (trader, market), except for the per-request
        meta.request_id. The prior integer-id-only variant is preserved: the same path now accepts every identity shape.

        Args:
            trader: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames). Unknown identities return 404.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Position timeline page

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied Not found. On this route a
                404 has THREE distinct causes; branch on error.reason. (1) error.reason="trader_not_tracked": the wallet
                is real and the URL is right, but the trader is not on the warm sync tier (the wallets we sync most
                often), so we capture no timeline for them. This is TERMINAL -- there is no Retry-After and no
                error.retry_at, because neither retrying nor re-spelling the path will ever succeed. Stop requesting
                this wallet. (2) no error.reason: the trader id or address does not resolve at all. Both carry
                error.code="not_found" (a FROZEN contract value), so error.reason is the discriminator -- and since this
                endpoint has singular and plural path spellings, "I used the wrong URL" is a plausible enough wrong
                guess that the distinction is worth branching on. (3) error.reason="market_out_of_scope" (#27311):
                condition_id names a market outside sports and esports, which 0xinsider serves exclusively. This is
                terminal too: stop requesting this market. The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
            await self._with_raw_response.get_position_timeline_by_id(
                trader,
                condition_id,
                limit=limit,
                cursor=cursor,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_trader(
        self,
        address: str,
        *,
        expand: list[Expand0XinsiderComTradersApiOrStr] | None = None,
        expand_query: list[ExpandVariantKiupkcOrStr] | None = None,
        max_age_s: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderResponse:
        """Returns a trader's grade (S through F), P&L, win rate, and optional strategy/category data. The path accepts
        either an Ethereum wallet address, a known trader username, or a trd_-prefixed trader ID emitted by this API. A
        wallet address this API does not track yet returns 200 with sync_status "unknown" instead of 404, so it can be
        polled. A value that is not a wallet address and matches no username or trader ID this API knows returns 404
        not_found with error.param address; it is never echoed back as a trader address. The additive
        ``stats.exact.total_volume`` field carries a decimal string with unit, scale and basis metadata; parse it with
        decimal-safe arithmetic and keep the numeric twin for display. P&L and stats cover sports and esports markets
        only (#29830): ``pnl.in_scope`` (#27311) is the wallet's sports and esports record, the P&L the 0xinsider
        profile headlines, and ``stats`` counts the same markets. The wallet-wide ``pnl.total``, ``pnl.net_total``,
        ``pnl.realized``, ``pnl.exact``, ``pnl.correction`` and ``stats.daily_win_rate`` are deprecated and never sent
        since 2026-10-27; ``pnl.unrealized`` stays wallet-wide.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            expand: Backward-compatible alias for expand. Repeatable: strategy, categories, trust. quant_metrics is
                accepted and returns nothing since 2026-10-27.
            expand_query: Include heavy fields and trust metadata. Repeatable: strategy, categories, trust.
                quant_metrics is accepted and returns nothing since 2026-10-27.
            max_age_s: Opt into a whole-response freshness ceiling in seconds. The server returns 200 only when
                data_quality.status is fresh and data_quality.as_of is no older than this value; otherwise it returns
                409 with error.reason=freshness_ceiling_unsatisfied. No refresh or alternate read is attempted.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader profile

        Raises:
            ApiError: The opt-in max_age_s ceiling could not be met. error.reason is freshness_ceiling_unsatisfied;
                error.freshness carries the requested ceiling, the measured age when available, the stored as_of clock,
                and data_quality_status. No refresh or alternate read is attempted. Invalid request parameter Missing or
                invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The address value names no trader: it is not a wallet address, and no
                username or trader ID this API knows matches it. error.code is not_found and error.param is address. A
                wallet address 0xinsider does not track yet is not an error; it returns 200 with sync_status "unknown".
                The handler did not answer inside the server's 30-second timeout. error.code is request_timeout. On GET
                and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither, because
                the request may have completed on the server: check its state before repeating it, and reuse its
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
            await self._with_raw_response.get_trader(
                address,
                expand=expand,
                expand_query=expand_query,
                max_age_s=max_age_s,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_trader_category_records(
        self,
        address: str,
        *,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderCategoriesResponse:
        """Returns one wallet's win record in every canonical category it has a settled market in: wins, decided (wins
        plus losses) and the rate, per category, busiest category first. These are the same counts the Pick of the Day
        holder chips carry. The Esports record also carries games: the wallet's record in each esports title it has a
        settled market in (LoL, CS2, Dota 2, Valorant, ...), the same per-game record the holder chips and GET
        /api/v1/market/{condition_id}/holders name in category_win_rate_game, with the same counts, floor and status
        rule; the Esports row itself stays the whole bucket, which is what a chip falls back to when a game record is
        thin. The basis is every settled market at any position size, which is NOT the basis of category_strengths on
        GET /api/v1/trader/{address}?expand=categories: that breakdown keeps the 20 USD notional floor and the
        entry-price rule its ranks depend on, so the two legitimately differ, in both directions. Measured on production
        2026-09-22 over the 122,497 wallet-category pairs with at least 20 decided markets on both bases: the floored
        rate was higher in 56.5% of pairs, lower in 34.5% and equal in 9.0%, median +0.6 points, p10 -4.6, p90 +9.8, and
        14.0% of pairs differ by 10 points or more. Neither rate corrects the other. The difference is not only small
        positions: on a 1-in-250 wallet sample the same day, admitted markets won 56.6% while markets dropped by the
        notional floor alone won 45.2% and markets dropped by the entry-price rule alone won 48.7%. The two tables also
        run on different clocks, this one rebuilt daily and that breakdown updated incrementally, so a same-day read can
        differ on timing alone. A category or game with fewer than min_decided_for_win_rate decided markets keeps its
        counts and returns win_rate null with status not_enough_data, so a caller can apply its own sample rule. A
        category the wallet has no settled market in is omitted entirely, and so is a game: an absent entry means no
        record, never a 0% record. A resolved trader with no settled market returns an empty records array (HTTP 200);
        an unknown address returns 404. Sports and esports only (#27311): records cover sports and esports categories
        only, so a wallet whose settled markets are all elsewhere returns an empty records array.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            category: Filter to one canonical category, matched through the same rollup every other category surface
                uses: soccer, EPL and champions league all reach Soccer, every esports label folds into Esports, and
                football is AMERICAN football and reaches Football. A filter that reaches Esports returns the Esports
                record with all of its games; a game is not a filter of its own, so ask for esports and read games. A
                sports or esports category the wallet has no record in answers 200 with an empty records array, never
                404. Sports and esports only (#27311): a category outside them, or a value that reaches no category,
                returns 400 bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader category win records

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
            await self._with_raw_response.get_trader_category_records(
                address,
                category=category,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_trader_context(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderContextResponse:
        """Returns a single structured context object for one trader: the full trader profile (same shape as GET
        /api/v1/trader/{address}) plus a position_summary (sync coverage and realized/unrealized P&L rollups, with an
        as_of open-position freshness clock), the data_as_of freshness timestamp (the open-position data's latest
        /positions snapshot, else last completed sync; the snapshot advances only open positions, so resolved counts and
        win rate still date to the last full sync; native realized P&L follows its accounting snapshot), and a
        freshness_note describing the point-in-time snapshot semantics. The path accepts an Ethereum wallet address
        (0x...), a known trader username, or a trd_-prefixed trader ID emitted by this API. position_summary is omitted
        when the trader is not in the local database or native net economics is unavailable; realized fields remain
        numeric when present; a wallet address this API does not track yet returns 200 with sync_status 'unknown' on the
        nested trader (no 404), while a value that is not a wallet address and matches no username or trader ID this API
        knows returns 404 not_found with error.param address. Append .md to the path for the Markdown rendering.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader context

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The address value names no
                trader: it is not a wallet address, and no username or trader ID this API knows matches it. error.code
                is not_found and error.param is address. A wallet address 0xinsider does not track yet is not an error;
                it returns 200 with sync_status "unknown". The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable, with two causes;
                branch on error.reason. (1) error.reason=read_model_warming: the position_summary read ran past its time
                budget twice on database pages that were not cached (it reads every position row the wallet has, so a
                wallet with a long history is the usual case). The pages those reads reached stay cached, so a retry
                after Retry-After (2 s) normally succeeds. The context is never served without its position_summary for
                this reason, and a partial breakdown is never served. (2) no error.reason: the Redis-backed
                authenticated rate limiter is unavailable and the middleware failed closed; Retry-After is the
                per-process outage cooldown. Both carry error.code=rate_limit_unavailable. ``error`` is ``ApiErrorModel
                | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trader_context(
                address,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_trader_context_markdown(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Returns a single human- and LLM-readable Markdown briefing for one trader: identity, grade, P&L, position
        coverage, and freshness. The path accepts an Ethereum wallet address (0x...), a known trader username, or a
        trd_-prefixed trader ID emitted by this API. A wallet address this API does not track yet still returns 200 with
        a degraded 'not yet synced' document (no 404). A value that is not a wallet address and matches no username or
        trader ID this API knows returns 404 not_found with error.param address, as the JSON error envelope. The
        Markdown variant does not emit an ETag and does not support conditional requests; use the JSON variant (drop the
        .md suffix) for ETag/If-None-Match handling.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader context document (Markdown)

        Raises:
            ApiError: Invalid request parameter Missing or invalid API key Active Pro subscription required. The key is
                valid but the account has no active Pro subscription; error.reason is subscription_inactive and
                error.message names the reactivation URL (https://0xinsider.com/billing). Permanent until a person
                reactivates: no Retry-After, never retry on a schedule. Account access denied The address value names no
                trader: it is not a wallet address, and no username or trader ID this API knows matches it. error.code
                is not_found and error.param is address. A wallet address 0xinsider does not track yet is not an error;
                it returns 200 with sync_status "unknown". The handler did not answer inside the server's 30-second
                timeout. error.code is request_timeout. On GET and HEAD the response carries Retry-After and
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable, with two causes;
                branch on error.reason. (1) error.reason=read_model_warming: the position_summary read ran past its time
                budget twice on database pages that were not cached (it reads every position row the wallet has, so a
                wallet with a long history is the usual case). The pages those reads reached stay cached, so a retry
                after Retry-After (2 s) normally succeeds. The context is never served without its position_summary for
                this reason, and a partial breakdown is never served. (2) no error.reason: the Redis-backed
                authenticated rate limiter is unavailable and the middleware failed closed; Retry-After is the
                per-process outage cooldown. Both carry error.code=rate_limit_unavailable. ``error`` is ``ApiErrorModel
                | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trader_context_markdown(
                address, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_trader_export_snapshot(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderExportResponse:
        """Returns export source-range, completeness, volume reconciliation, row-count estimate, and large-export policy
        for one trader. To download the full dataset programmatically, POST to this same path to submit an async export
        job (json | ndjson | csv), then poll the status route and follow the download route once ready.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API. Bare integer database IDs are not accepted.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader export snapshot metadata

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
            await self._with_raw_response.get_trader_export_snapshot(
                address, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_trader_export_status(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TraderExportJob:
        """Returns the job resource for a submitted export: status (queued | running | cancel_requested |
        reconcile_required | ready | failed | expired | cancelled), terminal, next_action and poll_after_s, the
        lifecycle timestamps, the retention window (expires_at) and, once the file is written, data_as_of and the
        artifact identity. A ready job past expires_at reads expired; a queued, running or reconciling job past
        expires_at reads failed. Work stops at retention safe points; completion and reconciliation cannot publish ready
        after expiry. The failure event carries failure_reason expired_before_completion and next_action resubmit;
        delivery never extends retention. A running job its owner cancelled reads cancel_requested until the worker
        stops, then cancelled. failed, cancelled and expired jobs stay readable for 48 hours, then 404.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Export job state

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
            await self._with_raw_response.get_trader_export_status(
                address, job_id, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_trader_grade_at(
        self,
        address: str,
        as_of: RFC3339DateTime,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderGradeAtResponse:
        """Reads one trader's recorded grade at as_of from prospective visibility evidence. Before the first recorded
        observation, after deletion, or during a grade-transition gap, status is unknown and grade is null; a recorded
        ungraded trader instead has status ungraded. available_from is the first proven observation for this trader, not
        a claim that earlier grades can be reconstructed. observed_at is when the grade writer began the transition and
        published_by is the later confirmation that the row was committed, not an exact commit time. Older observations
        have null model_version, model_build_sha and source_observed_by; do not substitute a current grade or a dated
        ranking row. The requested event time, publication bounds and model provenance are separate. Use a grade only
        when status is graded. This is additive; the current-grade trader and leaderboard operations do not change.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            as_of: RFC3339 instant whose historically visible grade is requested. Future instants are refused. Send the
                trade or decision time, not the ranking date.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Grade visibility at the requested instant, including explicit unknown coverage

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
            await self._with_raw_response.get_trader_grade_at(
                address,
                as_of,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    async def get_trader_pnl(
        self,
        address: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        sections: list[SectionOrStr] | None = None,
        sections_query: list[SectionsOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1TraderPnlResponse:
        """Returns a trader's sports and esports daily P&L time series and pre-derived stats: entries (daily realized
        P&L and its running sum), period stats (all/90d/30d/7d), monthly aggregation, per-year totals, the drawdown
        series, series_status, and realized, which reconciles the days with the wallet's Sports P&L
        (pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}): the days plus realized.undated_pnl equal it. A
        day's daily_change is the realized P&L of the wallet's sports and esports markets dated to that UTC day, the
        resolution day for a settled market, else the last trade day. series_status pending means the series is not
        computed yet; its empty sections never mean zero. A resolved trader with no sports or esports day returns an
        empty structured object (HTTP 200), as does a wallet that traded no sports or esports market (series_status
        ready, realized null, freshness_at its last completed sync; since 2026-10-29, #30589, #30657) or that trades
        only combos and holds no single sports or esports market (the same; since 2026-10-29, #30637); an unknown
        address returns 404. Optional from/to and sections bound what comes back: from/to clip the two daily series
        (entries, drawdown) to an inclusive UTC date window, and sections names which of the five sections the body
        carries. A request that sends none of the three receives the whole object and no data.view. A body built with
        any of them carries data.view, which names the bounds, the sections applied, the size of the full series and the
        last daily point before the window; a section the request excluded is absent from data, not null or empty.
        stats, monthly and year_totals keep their full-period definitions whatever the window says, so an economic value
        never changes meaning because a chart asked for seven days.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            from_: Inclusive UTC calendar-date lower bound in YYYY-MM-DD form for the daily series (entries and
                drawdown). Omit for the whole stored history. A value that is not a calendar date, or a from later than
                to, returns 400 bad_request with error.param from. Does not change stats, monthly or year_totals, which
                stay defined over the full history.
            to: Inclusive UTC calendar-date upper bound in YYYY-MM-DD form for the daily series (entries and drawdown).
                Omit for the whole stored history. A value that is not a calendar date returns 400 bad_request with
                error.param to. Does not change stats, monthly or year_totals.
            sections: Which sections of the object to return. Repeatable and comma-separated: entries, stats, monthly,
                year_totals, drawdown. Omit it, or send it empty, for all five. A section left out is absent from data.
                An unrecognized name returns 400 bad_request with error.param sections rather than being ignored, so a
                typo cannot look like a successful request that silently dropped the section you came for.
            sections_query: Backward-compatible bracket alias for sections, for clients that emit array keys. Repeatable
                and comma-separated: entries, stats, monthly, year_totals, drawdown.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Trader P&L object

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
            await self._with_raw_response.get_trader_pnl(
                address,
                from_=from_,
                to=to,
                sections=sections,
                sections_query=sections_query,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    async def get_whale_dataset_status(
        self, job_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> WhaleDatasetJob:
        """Read queued, running, cancel_requested, ready, failed, reconcile_required, expired or cancelled. Poll only
        while next_action is poll, after poll_after_s. Ready manifests contain count, content and compressed SHA-256,
        schema, filters, source, horizon, expiry and replay continuation. Deltas do not retain the finite time filter
        and can repeat rows; deduplicate by wt_ ID (payload.whale_alert_id when not expanded). This is an insertion
        feed, not update/delete CDC. Paid export scope; jobs are private to the credential owner. Shares the 20/day
        owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota.
        Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage
        is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Owner-scoped dataset lifecycle and immutable manifest when ready.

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
        return unwrap(await self._with_raw_response.get_whale_dataset_status(job_id, request_options=request_options))

    async def submit_trader_export(
        self,
        address: str,
        *,
        format_: FormatOrStr | None = Format.JSON,
        fresh: bool | None = False,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TraderExportJob:
        """Queues an async export of the trader's full dataset in the requested format (json default, ndjson, or csv)
        and returns the job resource. Poll the status route at poll_after_s until terminal is true, then follow the
        download route while status is 'ready' (until expires_at, 24 hours from submit). Reuse: without fresh=true, a
        live job for the same trader and format inside its retention window (queued, running, reconcile_required or
        ready) is returned with 200 instead of a new one, except a job its owner asked to cancel, which is never reused;
        its data_as_of says what its file is a snapshot of. With fresh=true only a queued job (which has not started
        reading) is reused; a running, reconciling or ready job is left alone and a new job is reserved, which consumes
        quota like any new job. Both decisions run under one per-account lock, so two concurrent submits cannot both
        reserve when one would have reused the other. Quotas are the per-user daily and per-address hourly export caps,
        keyed on the API key owner so an API key never widens its owner's quota. New full exports select one database
        read generation before delivery. JSON and NDJSON add export_metadata.generation (id, selected_at,
        consistency=repeatable_read, source_watermarks for positions, native P&L, categories and all matching trades),
        position_generation, provider_observations (provider values and observation/revision metadata),
        category_data_as_of, pnl_date_from/to, pnl_rows, pnl_row_limit (3650), markets_rows, markets_row_limit (50000),
        summary_basis and trades_basis. Summary counts cover all stored markets; the markets section retains its
        existing latest-activity 50000-row limit and P&L its earliest-3650-days limit. These are database consistency
        and section coverage facts, not a claim that providers observed every section simultaneously. CSV appends
        export_generation, export_selected_at and export_consistency columns. Downloaded objects also expose
        x-amz-meta-export-generation, x-amz-meta-export-selected-at, x-amz-meta-export-consistency,
        x-amz-meta-export-trades and x-amz-meta-export-provenance headers, including empty CSV files. Historical
        artifacts remain unchanged. Select CSV columns by name; JSON/NDJSON readers may ignore the additive fields. A
        read exceeding 600 seconds or an uncompressed artifact exceeding 2 GiB fails without publishing a partial file.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            format_: Output serialization. json = full envelope document (default); ndjson = full envelope as line 1
                then one trade object per line; csv = flat trades rows only.
            fresh: true: do not reuse a finished, running or reconciling job; only a queued job is reused, so the file
                is a snapshot read after this submit. Consumes quota when nothing is queued. Default false.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            A live job for this trader and format inside its retention window already exists and was reused; read its
            data_as_of and expires_at.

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
            await self._with_raw_response.submit_trader_export(
                address,
                format_=format_,
                fresh=fresh,
                x_query_validation=x_query_validation,
                request_options=request_options,
            ),
        )

    async def submit_whale_dataset(
        self,
        body: ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> WhaleDatasetJob:
        """Extract at most 1,000,000 rows and 256 MiB uncompressed; exceeding either bound fails the job and publishes
        no partial file. Window and filters freeze on admission; rows and source facts freeze on one worker database
        snapshot. NDJSON uses exact decimal strings, with no current grade or market enrichment. The manifest checkpoint
        includes already committed arrivals after to plus later/open writers, with intentional overlap. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.
        Sports and esports markets only (#27430): trades on any other market are left out of the file, and a
        condition_id naming such a market returns 404 not_found with error.reason market_out_of_scope before any job is
        reserved.

        Args:
            body: Finite past [from, to) window up to 31 days, with optional stable source filters. Identical live
                normalized requests reuse their job without another reservation. A failed or expired job can be
                resubmitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Owner-scoped dataset lifecycle and immutable manifest when ready.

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
        return unwrap(await self._with_raw_response.submit_whale_dataset(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTradersWithRawResponse:
        return self._with_raw_response


class TradersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_traders(
        self,
        body: ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TradersBatchResponse, BatchGetTradersErrorBody]:
        """Returns traders for 1-25 wallet addresses or known usernames. Results preserve request order, duplicate
        inputs return duplicate rows, and each item is charged one batch item unit before execution. A wallet address
        this API does not track yet returns data with sync_status "unknown", matching the single trader endpoint. A
        username, trd_ id or numeric trader id that resolves to no trader is a per-item not_found error with error.param
        "traders", never an ok row keyed on the input.

        Args:
            body: Batch trader lookup request. Supply 1-25 wallet addresses, usernames, trd_-prefixed IDs, or integer
                trader IDs. Optional expand flags apply to every item.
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
            url_template=self._server.default("/api/v1/traders/batch"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TradersBatchResponse],
            error_mapper=batch_get_traders_error_mapper,
            request_options=request_options,
        )

    def cancel_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TraderExportJob, CancelTraderExportErrorBody]:
        """Cancels a submitted export and returns the job resource, the same shape the status route returns. A queued
        job reads cancelled at once and no worker will start it. A running job reads cancel_requested until the worker
        reaches its next safe point, then cancelled: the worker checks every 5 seconds while it reads the snapshot and
        between upload parts, and once more at the last point before the file is published; a storage request already in
        flight finishes first (each is bounded at 120 seconds), and a partial upload is discarded. If the worker itself
        stops first, the job reads cancelled as that worker shuts down for a deploy, and otherwise within a minute of
        its 30-minute lease lapsing. A job a cancel can no longer reach is returned unchanged with 200: once its upload
        is being completed it finishes as ready (or reconcile_required, then ready or failed), and ready, failed,
        expired and cancelled jobs are terminal. A cancel never deletes a ready file; compare status before and after.
        Repeating the request is safe: it converges on the same state and never repeats a transition, so a client that
        lost the answer can send it again or read the status route. While terminal is false, poll the status route after
        poll_after_s. Quota is unchanged: the submit's reservation keeps counting toward the per-user daily and
        per-address hourly export caps for its full window, as a failed export's does, and a job its owner asked to
        cancel is never reused by a later submit, which reserves a new job. Webhook endpoints subscribed to
        export_job_cancelled receive it when the job reaches cancelled. An unknown job id, or a job owned by another
        account or submitted for another trader, answers 404 exactly as the status route does.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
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
            url_template=self._server.default("/api/v1/trader/{address}/export/cancel"),
            path_params=[param[str]("address", address)],
            query_params=[param[int]("job_id", job_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[TraderExportJob],
            error_mapper=cancel_trader_export_error_mapper,
            request_options=request_options,
        )

    def cancel_whale_dataset(
        self, job_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WhaleDatasetJob, CancelWhaleDatasetErrorBody]:
        """Cancel queued jobs immediately and request running jobs stop at their next safe point. Repeating cancel
        converges on the current state; cancellation after the completion fence leaves the artifact ready. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/datasets/whale-trades/{job_id}/cancel"),
            path_params=[param[int]("job_id", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WhaleDatasetJob],
            error_mapper=cancel_whale_dataset_error_mapper,
            request_options=request_options,
        )

    def download_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DownloadTraderExportErrorBody]:
        """Redirects (302) to a presigned URL lasting at most one hour and no later than the job's expires_at for the
        finished export file while the job status is 'ready' and expires_at has not passed. The file is gzip-compressed
        and served with the format's Content-Type (application/json, application/x-ndjson, or text/csv). Returns 400
        while the job is queued, running, cancel_requested or reconciling (poll the status route first) and for a failed
        or cancelled job (submit a new export); returns 410 with error.code not_found and error.reason export_expired
        once the retention window has passed, less than one whole second remains when signing, or the file has been
        retired, so the redirect never points at a file that is gone.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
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
            url_template=self._server.default("/api/v1/trader/{address}/export/download"),
            path_params=[param[str]("address", address)],
            query_params=[param[int]("job_id", job_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=download_trader_export_error_mapper,
            request_options=request_options,
        )

    def download_whale_dataset(
        self, job_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DownloadWhaleDatasetErrorBody]:
        """Download only a ready artifact; status handles failure and cancellation. Retired artifacts return 410 at
        serving time. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota
        and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker
        attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale
        alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/datasets/whale-trades/{job_id}/download"),
            path_params=[param[int]("job_id", job_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=empty_response,
            error_mapper=download_whale_dataset_error_mapper,
            request_options=request_options,
        )

    def get_position_timeline(
        self,
        address: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderPositionTimelineResponse, GetPositionTimelineErrorBody]:
        """Returns stored Polymarket fills for one tracked trader in one market, newest first, with outcome-specific
        running_amount and running_avg_price including earlier stored fills before pagination. Stored fills start
        2026-07-17; the timeline returns no fill before that date. The {address} segment accepts the same identity
        shapes as the plural alias: wallet, username, trd_-prefixed trader id, bare integer traders.id, or @username,
        resolved with precedence @username -> wallet -> trd_ -> integer -> username. A leading @ resolves the rest as a
        username only, which is how to reach an all-digit username that the integer rule reads as an id. Only warm-tier
        traders, the wallets we sync most often, are served; others return 404. The cumulative buy-weighted fill average
        is unchanged by sells. Split, merge, redemption and neg-risk activity are excluded; totals are not complete
        holdings or provider current-position avgPrice. Cursor-paginated; values stay stable across page sizes/cursors
        for unchanged source history.

        Args:
            address: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames); wallet matching is case-insensitive.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/position-timeline"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[str]("condition_id", condition_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderPositionTimelineResponse],
            error_mapper=get_position_timeline_error_mapper,
            request_options=request_options,
        )

    def get_position_timeline_by_id(
        self,
        trader: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TradersPositionTimelineResponse, GetPositionTimelineByIdErrorBody]:
        """Unified trader-timeline route (#4975). {trader} accepts all five identity shapes - 0x... wallet, username,
        trd_-prefixed trader id, bare integer id, and @username (a username lookup only, for all-digit usernames) -
        resolved by the single shared trader-identity resolver. Returns stored Polymarket fills for one tracked trader
        in one market, newest first, with server-computed running_amount and running_avg_price. Stored fills start
        2026-07-17; the timeline returns no fill before that date. Only warm-tier traders, the wallets we sync most
        often, are tracked; other traders return 404. Response payload matches the singular GET
        /api/v1/trader/{address}/position-timeline route for the same (trader, market), except for the per-request
        meta.request_id. The prior integer-id-only variant is preserved: the same path now accepts every identity shape.

        Args:
            trader: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames). Unknown identities return 404.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/traders/{trader}/position-timeline"),
            path_params=[param[str]("trader", trader)],
            query_params=[
                param[str]("condition_id", condition_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TradersPositionTimelineResponse],
            error_mapper=get_position_timeline_by_id_error_mapper,
            request_options=request_options,
        )

    def get_trader(
        self,
        address: str,
        *,
        expand: list[Expand0XinsiderComTradersApiOrStr] | None = None,
        expand_query: list[ExpandVariantKiupkcOrStr] | None = None,
        max_age_s: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderResponse, GetTraderErrorBody]:
        """Returns a trader's grade (S through F), P&L, win rate, and optional strategy/category data. The path accepts
        either an Ethereum wallet address, a known trader username, or a trd_-prefixed trader ID emitted by this API. A
        wallet address this API does not track yet returns 200 with sync_status "unknown" instead of 404, so it can be
        polled. A value that is not a wallet address and matches no username or trader ID this API knows returns 404
        not_found with error.param address; it is never echoed back as a trader address. The additive
        ``stats.exact.total_volume`` field carries a decimal string with unit, scale and basis metadata; parse it with
        decimal-safe arithmetic and keep the numeric twin for display. P&L and stats cover sports and esports markets
        only (#29830): ``pnl.in_scope`` (#27311) is the wallet's sports and esports record, the P&L the 0xinsider
        profile headlines, and ``stats`` counts the same markets. The wallet-wide ``pnl.total``, ``pnl.net_total``,
        ``pnl.realized``, ``pnl.exact``, ``pnl.correction`` and ``stats.daily_win_rate`` are deprecated and never sent
        since 2026-10-27; ``pnl.unrealized`` stays wallet-wide.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            expand: Backward-compatible alias for expand. Repeatable: strategy, categories, trust. quant_metrics is
                accepted and returns nothing since 2026-10-27.
            expand_query: Include heavy fields and trust metadata. Repeatable: strategy, categories, trust.
                quant_metrics is accepted and returns nothing since 2026-10-27.
            max_age_s: Opt into a whole-response freshness ceiling in seconds. The server returns 200 only when
                data_quality.status is fresh and data_quality.as_of is no older than this value; otherwise it returns
                409 with error.reason=freshness_ceiling_unsatisfied. No refresh or alternate read is attempted.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[list[Expand0XinsiderComTradersApiOrStr] | None]("expand[]", expand),
                param[list[ExpandVariantKiupkcOrStr] | None]("expand", expand_query),
                param[int | None]("max_age_s", max_age_s),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderResponse],
            error_mapper=get_trader_error_mapper,
            request_options=request_options,
        )

    def get_trader_category_records(
        self,
        address: str,
        *,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderCategoriesResponse, GetTraderCategoryRecordsErrorBody]:
        """Returns one wallet's win record in every canonical category it has a settled market in: wins, decided (wins
        plus losses) and the rate, per category, busiest category first. These are the same counts the Pick of the Day
        holder chips carry. The Esports record also carries games: the wallet's record in each esports title it has a
        settled market in (LoL, CS2, Dota 2, Valorant, ...), the same per-game record the holder chips and GET
        /api/v1/market/{condition_id}/holders name in category_win_rate_game, with the same counts, floor and status
        rule; the Esports row itself stays the whole bucket, which is what a chip falls back to when a game record is
        thin. The basis is every settled market at any position size, which is NOT the basis of category_strengths on
        GET /api/v1/trader/{address}?expand=categories: that breakdown keeps the 20 USD notional floor and the
        entry-price rule its ranks depend on, so the two legitimately differ, in both directions. Measured on production
        2026-09-22 over the 122,497 wallet-category pairs with at least 20 decided markets on both bases: the floored
        rate was higher in 56.5% of pairs, lower in 34.5% and equal in 9.0%, median +0.6 points, p10 -4.6, p90 +9.8, and
        14.0% of pairs differ by 10 points or more. Neither rate corrects the other. The difference is not only small
        positions: on a 1-in-250 wallet sample the same day, admitted markets won 56.6% while markets dropped by the
        notional floor alone won 45.2% and markets dropped by the entry-price rule alone won 48.7%. The two tables also
        run on different clocks, this one rebuilt daily and that breakdown updated incrementally, so a same-day read can
        differ on timing alone. A category or game with fewer than min_decided_for_win_rate decided markets keeps its
        counts and returns win_rate null with status not_enough_data, so a caller can apply its own sample rule. A
        category the wallet has no settled market in is omitted entirely, and so is a game: an absent entry means no
        record, never a 0% record. A resolved trader with no settled market returns an empty records array (HTTP 200);
        an unknown address returns 404. Sports and esports only (#27311): records cover sports and esports categories
        only, so a wallet whose settled markets are all elsewhere returns an empty records array.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            category: Filter to one canonical category, matched through the same rollup every other category surface
                uses: soccer, EPL and champions league all reach Soccer, every esports label folds into Esports, and
                football is AMERICAN football and reaches Football. A filter that reaches Esports returns the Esports
                record with all of its games; a game is not a filter of its own, so ask for esports and read games. A
                sports or esports category the wallet has no record in answers 200 with an empty records array, never
                404. Sports and esports only (#27311): a category outside them, or a value that reaches no category,
                returns 400 bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/categories"),
            path_params=[param[str]("address", address)],
            query_params=[param[str | None]("category", category)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderCategoriesResponse],
            error_mapper=get_trader_category_records_error_mapper,
            request_options=request_options,
        )

    def get_trader_context(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderContextResponse, GetTraderContextErrorBody]:
        """Returns a single structured context object for one trader: the full trader profile (same shape as GET
        /api/v1/trader/{address}) plus a position_summary (sync coverage and realized/unrealized P&L rollups, with an
        as_of open-position freshness clock), the data_as_of freshness timestamp (the open-position data's latest
        /positions snapshot, else last completed sync; the snapshot advances only open positions, so resolved counts and
        win rate still date to the last full sync; native realized P&L follows its accounting snapshot), and a
        freshness_note describing the point-in-time snapshot semantics. The path accepts an Ethereum wallet address
        (0x...), a known trader username, or a trd_-prefixed trader ID emitted by this API. position_summary is omitted
        when the trader is not in the local database or native net economics is unavailable; realized fields remain
        numeric when present; a wallet address this API does not track yet returns 200 with sync_status 'unknown' on the
        nested trader (no 404), while a value that is not a wallet address and matches no username or trader ID this API
        knows returns 404 not_found with error.param address. Append .md to the path for the Markdown rendering.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/context"),
            path_params=[param[str]("address", address)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderContextResponse],
            error_mapper=get_trader_context_error_mapper,
            request_options=request_options,
        )

    def get_trader_context_markdown(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, GetTraderContextMarkdownErrorBody]:
        """Returns a single human- and LLM-readable Markdown briefing for one trader: identity, grade, P&L, position
        coverage, and freshness. The path accepts an Ethereum wallet address (0x...), a known trader username, or a
        trd_-prefixed trader ID emitted by this API. A wallet address this API does not track yet still returns 200 with
        a degraded 'not yet synced' document (no 404). A value that is not a wallet address and matches no username or
        trader ID this API knows returns 404 not_found with error.param address, as the JSON error envelope. The
        Markdown variant does not emit an ETag and does not support conditional requests; use the JSON variant (drop the
        .md suffix) for ETag/If-None-Match handling.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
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
            url_template=self._server.default("/api/v1/trader/{address}/context.md"),
            path_params=[param[str]("address", address)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=text_decoder[str],
            error_mapper=get_trader_context_markdown_error_mapper,
            request_options=request_options,
        )

    def get_trader_export_snapshot(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderExportResponse, GetTraderExportSnapshotErrorBody]:
        """Returns export source-range, completeness, volume reconciliation, row-count estimate, and large-export policy
        for one trader. To download the full dataset programmatically, POST to this same path to submit an async export
        job (json | ndjson | csv), then poll the status route and follow the download route once ready.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API. Bare integer database IDs are not accepted.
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
            url_template=self._server.default("/api/v1/trader/{address}/export"),
            path_params=[param[str]("address", address)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderExportResponse],
            error_mapper=get_trader_export_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_trader_export_status(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TraderExportJob, GetTraderExportStatusErrorBody]:
        """Returns the job resource for a submitted export: status (queued | running | cancel_requested |
        reconcile_required | ready | failed | expired | cancelled), terminal, next_action and poll_after_s, the
        lifecycle timestamps, the retention window (expires_at) and, once the file is written, data_as_of and the
        artifact identity. A ready job past expires_at reads expired; a queued, running or reconciling job past
        expires_at reads failed. Work stops at retention safe points; completion and reconciliation cannot publish ready
        after expiry. The failure event carries failure_reason expired_before_completion and next_action resubmit;
        delivery never extends retention. A running job its owner cancelled reads cancel_requested until the worker
        stops, then cancelled. failed, cancelled and expired jobs stay readable for 48 hours, then 404.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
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
            url_template=self._server.default("/api/v1/trader/{address}/export/status"),
            path_params=[param[str]("address", address)],
            query_params=[param[int]("job_id", job_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[TraderExportJob],
            error_mapper=get_trader_export_status_error_mapper,
            request_options=request_options,
        )

    def get_trader_grade_at(
        self,
        address: str,
        as_of: RFC3339DateTime,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderGradeAtResponse, GetTraderGradeAtErrorBody]:
        """Reads one trader's recorded grade at as_of from prospective visibility evidence. Before the first recorded
        observation, after deletion, or during a grade-transition gap, status is unknown and grade is null; a recorded
        ungraded trader instead has status ungraded. available_from is the first proven observation for this trader, not
        a claim that earlier grades can be reconstructed. observed_at is when the grade writer began the transition and
        published_by is the later confirmation that the row was committed, not an exact commit time. Older observations
        have null model_version, model_build_sha and source_observed_by; do not substitute a current grade or a dated
        ranking row. The requested event time, publication bounds and model provenance are separate. Use a grade only
        when status is graded. This is additive; the current-grade trader and leaderboard operations do not change.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            as_of: RFC3339 instant whose historically visible grade is requested. Future instants are refused. Send the
                trade or decision time, not the ranking date.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/grade-at"),
            path_params=[param[str]("address", address)],
            query_params=[param[RFC3339DateTime]("as_of", as_of)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderGradeAtResponse],
            error_mapper=get_trader_grade_at_error_mapper,
            request_options=request_options,
        )

    def get_trader_pnl(
        self,
        address: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        sections: list[SectionOrStr] | None = None,
        sections_query: list[SectionsOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderPnlResponse, GetTraderPnlErrorBody]:
        """Returns a trader's sports and esports daily P&L time series and pre-derived stats: entries (daily realized
        P&L and its running sum), period stats (all/90d/30d/7d), monthly aggregation, per-year totals, the drawdown
        series, series_status, and realized, which reconciles the days with the wallet's Sports P&L
        (pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}): the days plus realized.undated_pnl equal it. A
        day's daily_change is the realized P&L of the wallet's sports and esports markets dated to that UTC day, the
        resolution day for a settled market, else the last trade day. series_status pending means the series is not
        computed yet; its empty sections never mean zero. A resolved trader with no sports or esports day returns an
        empty structured object (HTTP 200), as does a wallet that traded no sports or esports market (series_status
        ready, realized null, freshness_at its last completed sync; since 2026-10-29, #30589, #30657) or that trades
        only combos and holds no single sports or esports market (the same; since 2026-10-29, #30637); an unknown
        address returns 404. Optional from/to and sections bound what comes back: from/to clip the two daily series
        (entries, drawdown) to an inclusive UTC date window, and sections names which of the five sections the body
        carries. A request that sends none of the three receives the whole object and no data.view. A body built with
        any of them carries data.view, which names the bounds, the sections applied, the size of the full series and the
        last daily point before the window; a section the request excluded is absent from data, not null or empty.
        stats, monthly and year_totals keep their full-period definitions whatever the window says, so an economic value
        never changes meaning because a chart asked for seven days.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            from_: Inclusive UTC calendar-date lower bound in YYYY-MM-DD form for the daily series (entries and
                drawdown). Omit for the whole stored history. A value that is not a calendar date, or a from later than
                to, returns 400 bad_request with error.param from. Does not change stats, monthly or year_totals, which
                stay defined over the full history.
            to: Inclusive UTC calendar-date upper bound in YYYY-MM-DD form for the daily series (entries and drawdown).
                Omit for the whole stored history. A value that is not a calendar date returns 400 bad_request with
                error.param to. Does not change stats, monthly or year_totals.
            sections: Which sections of the object to return. Repeatable and comma-separated: entries, stats, monthly,
                year_totals, drawdown. Omit it, or send it empty, for all five. A section left out is absent from data.
                An unrecognized name returns 400 bad_request with error.param sections rather than being ignored, so a
                typo cannot look like a successful request that silently dropped the section you came for.
            sections_query: Backward-compatible bracket alias for sections, for clients that emit array keys. Repeatable
                and comma-separated: entries, stats, monthly, year_totals, drawdown.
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
            url_template=self._server.default("/api/v1/trader/{address}/pnl"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[str | None]("from", from_),
                param[str | None]("to", to),
                param[list[SectionOrStr] | None]("sections", sections),
                param[list[SectionsOrStr] | None]("sections[]", sections_query),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1TraderPnlResponse],
            error_mapper=get_trader_pnl_error_mapper,
            request_options=request_options,
        )

    def get_whale_dataset_status(
        self, job_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[WhaleDatasetJob, GetWhaleDatasetStatusErrorBody]:
        """Read queued, running, cancel_requested, ready, failed, reconcile_required, expired or cancelled. Poll only
        while next_action is poll, after poll_after_s. Ready manifests contain count, content and compressed SHA-256,
        schema, filters, source, horizon, expiry and replay continuation. Deltas do not retain the finite time filter
        and can repeat rows; deduplicate by wt_ ID (payload.whale_alert_id when not expanded). This is an insertion
        feed, not update/delete CDC. Paid export scope; jobs are private to the credential owner. Shares the 20/day
        owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota.
        Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage
        is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/datasets/whale-trades/{job_id}"),
            path_params=[param[int]("job_id", job_id)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WhaleDatasetJob],
            error_mapper=get_whale_dataset_status_error_mapper,
            request_options=request_options,
        )

    def submit_trader_export(
        self,
        address: str,
        *,
        format_: FormatOrStr | None = Format.JSON,
        fresh: bool | None = False,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TraderExportJob, SubmitTraderExportErrorBody]:
        """Queues an async export of the trader's full dataset in the requested format (json default, ndjson, or csv)
        and returns the job resource. Poll the status route at poll_after_s until terminal is true, then follow the
        download route while status is 'ready' (until expires_at, 24 hours from submit). Reuse: without fresh=true, a
        live job for the same trader and format inside its retention window (queued, running, reconcile_required or
        ready) is returned with 200 instead of a new one, except a job its owner asked to cancel, which is never reused;
        its data_as_of says what its file is a snapshot of. With fresh=true only a queued job (which has not started
        reading) is reused; a running, reconciling or ready job is left alone and a new job is reserved, which consumes
        quota like any new job. Both decisions run under one per-account lock, so two concurrent submits cannot both
        reserve when one would have reused the other. Quotas are the per-user daily and per-address hourly export caps,
        keyed on the API key owner so an API key never widens its owner's quota. New full exports select one database
        read generation before delivery. JSON and NDJSON add export_metadata.generation (id, selected_at,
        consistency=repeatable_read, source_watermarks for positions, native P&L, categories and all matching trades),
        position_generation, provider_observations (provider values and observation/revision metadata),
        category_data_as_of, pnl_date_from/to, pnl_rows, pnl_row_limit (3650), markets_rows, markets_row_limit (50000),
        summary_basis and trades_basis. Summary counts cover all stored markets; the markets section retains its
        existing latest-activity 50000-row limit and P&L its earliest-3650-days limit. These are database consistency
        and section coverage facts, not a claim that providers observed every section simultaneously. CSV appends
        export_generation, export_selected_at and export_consistency columns. Downloaded objects also expose
        x-amz-meta-export-generation, x-amz-meta-export-selected-at, x-amz-meta-export-consistency,
        x-amz-meta-export-trades and x-amz-meta-export-provenance headers, including empty CSV files. Historical
        artifacts remain unchanged. Select CSV columns by name; JSON/NDJSON readers may ignore the additive fields. A
        read exceeding 600 seconds or an uncompressed artifact exceeding 2 GiB fails without publishing a partial file.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            format_: Output serialization. json = full envelope document (default); ndjson = full envelope as line 1
                then one trade object per line; csv = flat trades rows only.
            fresh: true: do not reuse a finished, running or reconciling job; only a queued job is reused, so the file
                is a snapshot read after this submit. Consumes quota when nothing is queued. Default false.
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
            url_template=self._server.default("/api/v1/trader/{address}/export"),
            path_params=[param[str]("address", address)],
            query_params=[param[FormatOrStr | None]("format", format_), param[bool | None]("fresh", fresh)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[TraderExportJob],
            error_mapper=submit_trader_export_error_mapper,
            request_options=request_options,
        )

    def submit_whale_dataset(
        self,
        body: ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[WhaleDatasetJob, SubmitWhaleDatasetErrorBody]:
        """Extract at most 1,000,000 rows and 256 MiB uncompressed; exceeding either bound fails the job and publishes
        no partial file. Window and filters freeze on admission; rows and source facts freeze on one worker database
        snapshot. NDJSON uses exact decimal strings, with no current grade or market enrichment. The manifest checkpoint
        includes already committed arrivals after to plus later/open writers, with intentional overlap. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.
        Sports and esports markets only (#27430): trades on any other market are left out of the file, and a
        condition_id naming such a market returns 404 not_found with error.reason market_out_of_scope before any job is
        reserved.

        Args:
            body: Finite past [from, to) window up to 31 days, with optional stable source filters. Identical live
                normalized requests reuse their job without another reservation. A failed or expired job can be
                resubmitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/datasets/whale-trades"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict](body),
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[WhaleDatasetJob],
            error_mapper=submit_whale_dataset_error_mapper,
            request_options=request_options,
        )


class AsyncTradersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_traders(
        self,
        body: ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TradersBatchResponse, BatchGetTradersErrorBody]:
        """Returns traders for 1-25 wallet addresses or known usernames. Results preserve request order, duplicate
        inputs return duplicate rows, and each item is charged one batch item unit before execution. A wallet address
        this API does not track yet returns data with sync_status "unknown", matching the single trader endpoint. A
        username, trd_ id or numeric trader id that resolves to no trader is a per-item not_found error with error.param
        "traders", never an ok row keyed on the input.

        Args:
            body: Batch trader lookup request. Supply 1-25 wallet addresses, usernames, trd_-prefixed IDs, or integer
                trader IDs. Optional expand flags apply to every item.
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
            url_template=self._server.default("/api/v1/traders/batch"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TradersBatchResponse],
            error_mapper=batch_get_traders_error_mapper,
            request_options=request_options,
        )

    async def cancel_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TraderExportJob, CancelTraderExportErrorBody]:
        """Cancels a submitted export and returns the job resource, the same shape the status route returns. A queued
        job reads cancelled at once and no worker will start it. A running job reads cancel_requested until the worker
        reaches its next safe point, then cancelled: the worker checks every 5 seconds while it reads the snapshot and
        between upload parts, and once more at the last point before the file is published; a storage request already in
        flight finishes first (each is bounded at 120 seconds), and a partial upload is discarded. If the worker itself
        stops first, the job reads cancelled as that worker shuts down for a deploy, and otherwise within a minute of
        its 30-minute lease lapsing. A job a cancel can no longer reach is returned unchanged with 200: once its upload
        is being completed it finishes as ready (or reconcile_required, then ready or failed), and ready, failed,
        expired and cancelled jobs are terminal. A cancel never deletes a ready file; compare status before and after.
        Repeating the request is safe: it converges on the same state and never repeats a transition, so a client that
        lost the answer can send it again or read the status route. While terminal is false, poll the status route after
        poll_after_s. Quota is unchanged: the submit's reservation keeps counting toward the per-user daily and
        per-address hourly export caps for its full window, as a failed export's does, and a job its owner asked to
        cancel is never reused by a later submit, which reserves a new job. Webhook endpoints subscribed to
        export_job_cancelled receive it when the job reaches cancelled. An unknown job id, or a job owned by another
        account or submitted for another trader, answers 404 exactly as the status route does.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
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
            url_template=self._server.default("/api/v1/trader/{address}/export/cancel"),
            path_params=[param[str]("address", address)],
            query_params=[param[int]("job_id", job_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[TraderExportJob],
            error_mapper=cancel_trader_export_error_mapper,
            request_options=request_options,
        )

    async def cancel_whale_dataset(
        self, job_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WhaleDatasetJob, CancelWhaleDatasetErrorBody]:
        """Cancel queued jobs immediately and request running jobs stop at their next safe point. Repeating cancel
        converges on the current state; cancellation after the completion fence leaves the artifact ready. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/datasets/whale-trades/{job_id}/cancel"),
            path_params=[param[int]("job_id", job_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WhaleDatasetJob],
            error_mapper=cancel_whale_dataset_error_mapper,
            request_options=request_options,
        )

    async def download_trader_export(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DownloadTraderExportErrorBody]:
        """Redirects (302) to a presigned URL lasting at most one hour and no later than the job's expires_at for the
        finished export file while the job status is 'ready' and expires_at has not passed. The file is gzip-compressed
        and served with the format's Content-Type (application/json, application/x-ndjson, or text/csv). Returns 400
        while the job is queued, running, cancel_requested or reconciling (poll the status route first) and for a failed
        or cancelled job (submit a new export); returns 410 with error.code not_found and error.reason export_expired
        once the retention window has passed, less than one whole second remains when signing, or the file has been
        retired, so the redirect never points at a file that is gone.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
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
            url_template=self._server.default("/api/v1/trader/{address}/export/download"),
            path_params=[param[str]("address", address)],
            query_params=[param[int]("job_id", job_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=download_trader_export_error_mapper,
            request_options=request_options,
        )

    async def download_whale_dataset(
        self, job_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DownloadWhaleDatasetErrorBody]:
        """Download only a ready artifact; status handles failure and cancellation. Retired artifacts return 410 at
        serving time. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota
        and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker
        attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale
        alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/datasets/whale-trades/{job_id}/download"),
            path_params=[param[int]("job_id", job_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_empty_response,
            error_mapper=download_whale_dataset_error_mapper,
            request_options=request_options,
        )

    async def get_position_timeline(
        self,
        address: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderPositionTimelineResponse, GetPositionTimelineErrorBody]:
        """Returns stored Polymarket fills for one tracked trader in one market, newest first, with outcome-specific
        running_amount and running_avg_price including earlier stored fills before pagination. Stored fills start
        2026-07-17; the timeline returns no fill before that date. The {address} segment accepts the same identity
        shapes as the plural alias: wallet, username, trd_-prefixed trader id, bare integer traders.id, or @username,
        resolved with precedence @username -> wallet -> trd_ -> integer -> username. A leading @ resolves the rest as a
        username only, which is how to reach an all-digit username that the integer rule reads as an id. Only warm-tier
        traders, the wallets we sync most often, are served; others return 404. The cumulative buy-weighted fill average
        is unchanged by sells. Split, merge, redemption and neg-risk activity are excluded; totals are not complete
        holdings or provider current-position avgPrice. Cursor-paginated; values stay stable across page sizes/cursors
        for unchanged source history.

        Args:
            address: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames); wallet matching is case-insensitive.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/position-timeline"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[str]("condition_id", condition_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderPositionTimelineResponse],
            error_mapper=get_position_timeline_error_mapper,
            request_options=request_options,
        )

    async def get_position_timeline_by_id(
        self,
        trader: str,
        condition_id: str,
        *,
        limit: int | None = 20,
        cursor: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TradersPositionTimelineResponse, GetPositionTimelineByIdErrorBody]:
        """Unified trader-timeline route (#4975). {trader} accepts all five identity shapes - 0x... wallet, username,
        trd_-prefixed trader id, bare integer id, and @username (a username lookup only, for all-digit usernames) -
        resolved by the single shared trader-identity resolver. Returns stored Polymarket fills for one tracked trader
        in one market, newest first, with server-computed running_amount and running_avg_price. Stored fills start
        2026-07-17; the timeline returns no fill before that date. Only warm-tier traders, the wallets we sync most
        often, are tracked; other traders return 404. Response payload matches the singular GET
        /api/v1/trader/{address}/position-timeline route for the same (trader, market), except for the per-request
        meta.request_id. The prior integer-id-only variant is preserved: the same path now accepts every identity shape.

        Args:
            trader: Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id,
                or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @
                forces a username lookup, for all-digit usernames). Unknown identities return 404.
            condition_id: Market condition_id. One timeline per (trader, market).
            limit: Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.
            cursor: Pagination cursor from previous response's next_cursor.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/traders/{trader}/position-timeline"),
            path_params=[param[str]("trader", trader)],
            query_params=[
                param[str]("condition_id", condition_id),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TradersPositionTimelineResponse],
            error_mapper=get_position_timeline_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_trader(
        self,
        address: str,
        *,
        expand: list[Expand0XinsiderComTradersApiOrStr] | None = None,
        expand_query: list[ExpandVariantKiupkcOrStr] | None = None,
        max_age_s: int | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderResponse, GetTraderErrorBody]:
        """Returns a trader's grade (S through F), P&L, win rate, and optional strategy/category data. The path accepts
        either an Ethereum wallet address, a known trader username, or a trd_-prefixed trader ID emitted by this API. A
        wallet address this API does not track yet returns 200 with sync_status "unknown" instead of 404, so it can be
        polled. A value that is not a wallet address and matches no username or trader ID this API knows returns 404
        not_found with error.param address; it is never echoed back as a trader address. The additive
        ``stats.exact.total_volume`` field carries a decimal string with unit, scale and basis metadata; parse it with
        decimal-safe arithmetic and keep the numeric twin for display. P&L and stats cover sports and esports markets
        only (#29830): ``pnl.in_scope`` (#27311) is the wallet's sports and esports record, the P&L the 0xinsider
        profile headlines, and ``stats`` counts the same markets. The wallet-wide ``pnl.total``, ``pnl.net_total``,
        ``pnl.realized``, ``pnl.exact``, ``pnl.correction`` and ``stats.daily_win_rate`` are deprecated and never sent
        since 2026-10-27; ``pnl.unrealized`` stays wallet-wide.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            expand: Backward-compatible alias for expand. Repeatable: strategy, categories, trust. quant_metrics is
                accepted and returns nothing since 2026-10-27.
            expand_query: Include heavy fields and trust metadata. Repeatable: strategy, categories, trust.
                quant_metrics is accepted and returns nothing since 2026-10-27.
            max_age_s: Opt into a whole-response freshness ceiling in seconds. The server returns 200 only when
                data_quality.status is fresh and data_quality.as_of is no older than this value; otherwise it returns
                409 with error.reason=freshness_ceiling_unsatisfied. No refresh or alternate read is attempted.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[list[Expand0XinsiderComTradersApiOrStr] | None]("expand[]", expand),
                param[list[ExpandVariantKiupkcOrStr] | None]("expand", expand_query),
                param[int | None]("max_age_s", max_age_s),
            ],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderResponse],
            error_mapper=get_trader_error_mapper,
            request_options=request_options,
        )

    async def get_trader_category_records(
        self,
        address: str,
        *,
        category: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderCategoriesResponse, GetTraderCategoryRecordsErrorBody]:
        """Returns one wallet's win record in every canonical category it has a settled market in: wins, decided (wins
        plus losses) and the rate, per category, busiest category first. These are the same counts the Pick of the Day
        holder chips carry. The Esports record also carries games: the wallet's record in each esports title it has a
        settled market in (LoL, CS2, Dota 2, Valorant, ...), the same per-game record the holder chips and GET
        /api/v1/market/{condition_id}/holders name in category_win_rate_game, with the same counts, floor and status
        rule; the Esports row itself stays the whole bucket, which is what a chip falls back to when a game record is
        thin. The basis is every settled market at any position size, which is NOT the basis of category_strengths on
        GET /api/v1/trader/{address}?expand=categories: that breakdown keeps the 20 USD notional floor and the
        entry-price rule its ranks depend on, so the two legitimately differ, in both directions. Measured on production
        2026-09-22 over the 122,497 wallet-category pairs with at least 20 decided markets on both bases: the floored
        rate was higher in 56.5% of pairs, lower in 34.5% and equal in 9.0%, median +0.6 points, p10 -4.6, p90 +9.8, and
        14.0% of pairs differ by 10 points or more. Neither rate corrects the other. The difference is not only small
        positions: on a 1-in-250 wallet sample the same day, admitted markets won 56.6% while markets dropped by the
        notional floor alone won 45.2% and markets dropped by the entry-price rule alone won 48.7%. The two tables also
        run on different clocks, this one rebuilt daily and that breakdown updated incrementally, so a same-day read can
        differ on timing alone. A category or game with fewer than min_decided_for_win_rate decided markets keeps its
        counts and returns win_rate null with status not_enough_data, so a caller can apply its own sample rule. A
        category the wallet has no settled market in is omitted entirely, and so is a game: an absent entry means no
        record, never a 0% record. A resolved trader with no settled market returns an empty records array (HTTP 200);
        an unknown address returns 404. Sports and esports only (#27311): records cover sports and esports categories
        only, so a wallet whose settled markets are all elsewhere returns an empty records array.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            category: Filter to one canonical category, matched through the same rollup every other category surface
                uses: soccer, EPL and champions league all reach Soccer, every esports label folds into Esports, and
                football is AMERICAN football and reaches Football. A filter that reaches Esports returns the Esports
                record with all of its games; a game is not a filter of its own, so ask for esports and read games. A
                sports or esports category the wallet has no record in answers 200 with an empty records array, never
                404. Sports and esports only (#27311): a category outside them, or a value that reaches no category,
                returns 400 bad_request with param category and names the accepted buckets.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/categories"),
            path_params=[param[str]("address", address)],
            query_params=[param[str | None]("category", category)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderCategoriesResponse],
            error_mapper=get_trader_category_records_error_mapper,
            request_options=request_options,
        )

    async def get_trader_context(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderContextResponse, GetTraderContextErrorBody]:
        """Returns a single structured context object for one trader: the full trader profile (same shape as GET
        /api/v1/trader/{address}) plus a position_summary (sync coverage and realized/unrealized P&L rollups, with an
        as_of open-position freshness clock), the data_as_of freshness timestamp (the open-position data's latest
        /positions snapshot, else last completed sync; the snapshot advances only open positions, so resolved counts and
        win rate still date to the last full sync; native realized P&L follows its accounting snapshot), and a
        freshness_note describing the point-in-time snapshot semantics. The path accepts an Ethereum wallet address
        (0x...), a known trader username, or a trd_-prefixed trader ID emitted by this API. position_summary is omitted
        when the trader is not in the local database or native net economics is unavailable; realized fields remain
        numeric when present; a wallet address this API does not track yet returns 200 with sync_status 'unknown' on the
        nested trader (no 404), while a value that is not a wallet address and matches no username or trader ID this API
        knows returns 404 not_found with error.param address. Append .md to the path for the Markdown rendering.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/context"),
            path_params=[param[str]("address", address)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderContextResponse],
            error_mapper=get_trader_context_error_mapper,
            request_options=request_options,
        )

    async def get_trader_context_markdown(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, GetTraderContextMarkdownErrorBody]:
        """Returns a single human- and LLM-readable Markdown briefing for one trader: identity, grade, P&L, position
        coverage, and freshness. The path accepts an Ethereum wallet address (0x...), a known trader username, or a
        trd_-prefixed trader ID emitted by this API. A wallet address this API does not track yet still returns 200 with
        a degraded 'not yet synced' document (no 404). A value that is not a wallet address and matches no username or
        trader ID this API knows returns 404 not_found with error.param address, as the JSON error envelope. The
        Markdown variant does not emit an ETag and does not support conditional requests; use the JSON variant (drop the
        .md suffix) for ETag/If-None-Match handling.

        Args:
            address: Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this
                API.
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
            url_template=self._server.default("/api/v1/trader/{address}/context.md"),
            path_params=[param[str]("address", address)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_text_decoder[str],
            error_mapper=get_trader_context_markdown_error_mapper,
            request_options=request_options,
        )

    async def get_trader_export_snapshot(
        self,
        address: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderExportResponse, GetTraderExportSnapshotErrorBody]:
        """Returns export source-range, completeness, volume reconciliation, row-count estimate, and large-export policy
        for one trader. To download the full dataset programmatically, POST to this same path to submit an async export
        job (json | ndjson | csv), then poll the status route and follow the download route once ready.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API. Bare integer database IDs are not accepted.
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
            url_template=self._server.default("/api/v1/trader/{address}/export"),
            path_params=[param[str]("address", address)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderExportResponse],
            error_mapper=get_trader_export_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_trader_export_status(
        self,
        address: str,
        job_id: int,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TraderExportJob, GetTraderExportStatusErrorBody]:
        """Returns the job resource for a submitted export: status (queued | running | cancel_requested |
        reconcile_required | ready | failed | expired | cancelled), terminal, next_action and poll_after_s, the
        lifecycle timestamps, the retention window (expires_at) and, once the file is written, data_as_of and the
        artifact identity. A ready job past expires_at reads expired; a queued, running or reconciling job past
        expires_at reads failed. Work stops at retention safe points; completion and reconciliation cannot publish ready
        after expiry. The failure event carries failure_reason expired_before_completion and next_action resubmit;
        delivery never extends retention. A running job its owner cancelled reads cancel_requested until the worker
        stops, then cancelled. failed, cancelled and expired jobs stay readable for 48 hours, then 404.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            job_id: Export job id returned by the submit route.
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
            url_template=self._server.default("/api/v1/trader/{address}/export/status"),
            path_params=[param[str]("address", address)],
            query_params=[param[int]("job_id", job_id)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[TraderExportJob],
            error_mapper=get_trader_export_status_error_mapper,
            request_options=request_options,
        )

    async def get_trader_grade_at(
        self,
        address: str,
        as_of: RFC3339DateTime,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderGradeAtResponse, GetTraderGradeAtErrorBody]:
        """Reads one trader's recorded grade at as_of from prospective visibility evidence. Before the first recorded
        observation, after deletion, or during a grade-transition gap, status is unknown and grade is null; a recorded
        ungraded trader instead has status ungraded. available_from is the first proven observation for this trader, not
        a claim that earlier grades can be reconstructed. observed_at is when the grade writer began the transition and
        published_by is the later confirmation that the row was committed, not an exact commit time. Older observations
        have null model_version, model_build_sha and source_observed_by; do not substitute a current grade or a dated
        ranking row. The requested event time, publication bounds and model provenance are separate. Use a grade only
        when status is graded. This is additive; the current-grade trader and leaderboard operations do not change.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            as_of: RFC3339 instant whose historically visible grade is requested. Future instants are refused. Send the
                trade or decision time, not the ranking date.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/trader/{address}/grade-at"),
            path_params=[param[str]("address", address)],
            query_params=[param[RFC3339DateTime]("as_of", as_of)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderGradeAtResponse],
            error_mapper=get_trader_grade_at_error_mapper,
            request_options=request_options,
        )

    async def get_trader_pnl(
        self,
        address: str,
        *,
        from_: str | None = None,
        to: str | None = None,
        sections: list[SectionOrStr] | None = None,
        sections_query: list[SectionsOrStr] | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1TraderPnlResponse, GetTraderPnlErrorBody]:
        """Returns a trader's sports and esports daily P&L time series and pre-derived stats: entries (daily realized
        P&L and its running sum), period stats (all/90d/30d/7d), monthly aggregation, per-year totals, the drawdown
        series, series_status, and realized, which reconciles the days with the wallet's Sports P&L
        (pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}): the days plus realized.undated_pnl equal it. A
        day's daily_change is the realized P&L of the wallet's sports and esports markets dated to that UTC day, the
        resolution day for a settled market, else the last trade day. series_status pending means the series is not
        computed yet; its empty sections never mean zero. A resolved trader with no sports or esports day returns an
        empty structured object (HTTP 200), as does a wallet that traded no sports or esports market (series_status
        ready, realized null, freshness_at its last completed sync; since 2026-10-29, #30589, #30657) or that trades
        only combos and holds no single sports or esports market (the same; since 2026-10-29, #30637); an unknown
        address returns 404. Optional from/to and sections bound what comes back: from/to clip the two daily series
        (entries, drawdown) to an inclusive UTC date window, and sections names which of the five sections the body
        carries. A request that sends none of the three receives the whole object and no data.view. A body built with
        any of them carries data.view, which names the bounds, the sections applied, the size of the full series and the
        last daily point before the window; a section the request excluded is absent from data, not null or empty.
        stats, monthly and year_totals keep their full-period definitions whatever the window says, so an economic value
        never changes meaning because a chart asked for seven days.

        Args:
            address: Wallet address (0x...), username, or trd_-prefixed trader id.
            from_: Inclusive UTC calendar-date lower bound in YYYY-MM-DD form for the daily series (entries and
                drawdown). Omit for the whole stored history. A value that is not a calendar date, or a from later than
                to, returns 400 bad_request with error.param from. Does not change stats, monthly or year_totals, which
                stay defined over the full history.
            to: Inclusive UTC calendar-date upper bound in YYYY-MM-DD form for the daily series (entries and drawdown).
                Omit for the whole stored history. A value that is not a calendar date returns 400 bad_request with
                error.param to. Does not change stats, monthly or year_totals.
            sections: Which sections of the object to return. Repeatable and comma-separated: entries, stats, monthly,
                year_totals, drawdown. Omit it, or send it empty, for all five. A section left out is absent from data.
                An unrecognized name returns 400 bad_request with error.param sections rather than being ignored, so a
                typo cannot look like a successful request that silently dropped the section you came for.
            sections_query: Backward-compatible bracket alias for sections, for clients that emit array keys. Repeatable
                and comma-separated: entries, stats, monthly, year_totals, drawdown.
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
            url_template=self._server.default("/api/v1/trader/{address}/pnl"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[str | None]("from", from_),
                param[str | None]("to", to),
                param[list[SectionOrStr] | None]("sections", sections),
                param[list[SectionsOrStr] | None]("sections[]", sections_query),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1TraderPnlResponse],
            error_mapper=get_trader_pnl_error_mapper,
            request_options=request_options,
        )

    async def get_whale_dataset_status(
        self, job_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[WhaleDatasetJob, GetWhaleDatasetStatusErrorBody]:
        """Read queued, running, cancel_requested, ready, failed, reconcile_required, expired or cancelled. Poll only
        while next_action is poll, after poll_after_s. Ready manifests contain count, content and compressed SHA-256,
        schema, filters, source, horizon, expiry and replay continuation. Deltas do not retain the finite time filter
        and can repeat rows; deduplicate by wt_ ID (payload.whale_alert_id when not expanded). This is an insertion
        feed, not update/delete CDC. Paid export scope; jobs are private to the credential owner. Shares the 20/day
        owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota.
        Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage
        is whale alerts, not all provider fills.

        Args:
            job_id: Dataset job ID returned by submit; another owner or a trader export returns 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/v1/datasets/whale-trades/{job_id}"),
            path_params=[param[int]("job_id", job_id)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WhaleDatasetJob],
            error_mapper=get_whale_dataset_status_error_mapper,
            request_options=request_options,
        )

    async def submit_trader_export(
        self,
        address: str,
        *,
        format_: FormatOrStr | None = Format.JSON,
        fresh: bool | None = False,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TraderExportJob, SubmitTraderExportErrorBody]:
        """Queues an async export of the trader's full dataset in the requested format (json default, ndjson, or csv)
        and returns the job resource. Poll the status route at poll_after_s until terminal is true, then follow the
        download route while status is 'ready' (until expires_at, 24 hours from submit). Reuse: without fresh=true, a
        live job for the same trader and format inside its retention window (queued, running, reconcile_required or
        ready) is returned with 200 instead of a new one, except a job its owner asked to cancel, which is never reused;
        its data_as_of says what its file is a snapshot of. With fresh=true only a queued job (which has not started
        reading) is reused; a running, reconciling or ready job is left alone and a new job is reserved, which consumes
        quota like any new job. Both decisions run under one per-account lock, so two concurrent submits cannot both
        reserve when one would have reused the other. Quotas are the per-user daily and per-address hourly export caps,
        keyed on the API key owner so an API key never widens its owner's quota. New full exports select one database
        read generation before delivery. JSON and NDJSON add export_metadata.generation (id, selected_at,
        consistency=repeatable_read, source_watermarks for positions, native P&L, categories and all matching trades),
        position_generation, provider_observations (provider values and observation/revision metadata),
        category_data_as_of, pnl_date_from/to, pnl_rows, pnl_row_limit (3650), markets_rows, markets_row_limit (50000),
        summary_basis and trades_basis. Summary counts cover all stored markets; the markets section retains its
        existing latest-activity 50000-row limit and P&L its earliest-3650-days limit. These are database consistency
        and section coverage facts, not a claim that providers observed every section simultaneously. CSV appends
        export_generation, export_selected_at and export_consistency columns. Downloaded objects also expose
        x-amz-meta-export-generation, x-amz-meta-export-selected-at, x-amz-meta-export-consistency,
        x-amz-meta-export-trades and x-amz-meta-export-provenance headers, including empty CSV files. Historical
        artifacts remain unchanged. Select CSV columns by name; JSON/NDJSON readers may ignore the additive fields. A
        read exceeding 600 seconds or an uncompressed artifact exceeding 2 GiB fails without publishing a partial file.

        Args:
            address: Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID
                emitted by this API.
            format_: Output serialization. json = full envelope document (default); ndjson = full envelope as line 1
                then one trade object per line; csv = flat trades rows only.
            fresh: true: do not reuse a finished, running or reconciling job; only a queued job is reused, so the file
                is a snapshot read after this submit. Consumes quota when nothing is queued. Default false.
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
            url_template=self._server.default("/api/v1/trader/{address}/export"),
            path_params=[param[str]("address", address)],
            query_params=[param[FormatOrStr | None]("format", format_), param[bool | None]("fresh", fresh)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[TraderExportJob],
            error_mapper=submit_trader_export_error_mapper,
            request_options=request_options,
        )

    async def submit_whale_dataset(
        self,
        body: ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[WhaleDatasetJob, SubmitWhaleDatasetErrorBody]:
        """Extract at most 1,000,000 rows and 256 MiB uncompressed; exceeding either bound fails the job and publishes
        no partial file. Window and filters freeze on admission; rows and source facts freeze on one worker database
        snapshot. NDJSON uses exact decimal strings, with no current grade or market enrichment. The manifest checkpoint
        includes already committed arrivals after to plus later/open writers, with intentional overlap. Paid export
        scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission
        with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no
        partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.
        Sports and esports markets only (#27430): trades on any other market are left out of the file, and a
        condition_id naming such a market returns 404 not_found with error.reason market_out_of_scope before any job is
        reserved.

        Args:
            body: Finite past [from, to) window up to 31 days, with optional stable source filters. Identical live
                normalized requests reuse their job without another reservation. A failed or expired job can be
                resubmitted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/v1/datasets/whale-trades"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict](body),
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[WhaleDatasetJob],
            error_mapper=submit_whale_dataset_error_mapper,
            request_options=request_options,
        )
