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
from ..errors.get_daily_report_snapshot_error import (
    GetDailyReportSnapshotErrorBody,
    get_daily_report_snapshot_error_mapper,
)
from ..errors.get_monthly_report_snapshot_error import (
    GetMonthlyReportSnapshotErrorBody,
    get_monthly_report_snapshot_error_mapper,
)
from ..errors.get_reports_error import GetReportsErrorBody, get_reports_error_mapper
from ..errors.get_weekly_report_snapshot_error import (
    GetWeeklyReportSnapshotErrorBody,
    get_weekly_report_snapshot_error_mapper,
)
from ..models.api_v1_reports_daily_response import ApiV1ReportsDailyResponse
from ..models.api_v1_reports_monthly_response import ApiV1ReportsMonthlyResponse
from ..models.api_v1_reports_response import ApiV1ReportsResponse
from ..models.api_v1_reports_weekly_response import ApiV1ReportsWeeklyResponse
from ..models.enums.granularity import GranularityOrStr
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class Reports:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReportsWithRawResponse(client, server, auth)

    def get_daily_report_snapshot(
        self,
        date: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsDailyResponse:
        """Returns a dated daily whale-activity report snapshot with source_range, snapshot.status, completeness, and
        reconciliation metadata. Report whale volume is local whale-alert activity volume, not provider lifetime trader
        volume.

        Args:
            date: UTC report date in YYYY-MM-DD format, from 2024-03-01 (the first day report data covers) through
                tomorrow UTC. Any other date returns 400 bad_request with error.param=date.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Daily report snapshot

        Raises:
            ApiError: Invalid request parameter. A date before 2024-03-01, the first day report data covers, or after
                tomorrow UTC returns 400 bad_request with error.param=date. Missing or invalid API key Active Pro
                subscription required. The key is valid but the account has no active Pro subscription; error.reason is
                subscription_inactive and error.message names the reactivation URL (https://0xinsider.com/billing).
                Permanent until a person reactivates: no Retry-After, never retry on a schedule. Account access denied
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
            self._with_raw_response.get_daily_report_snapshot(
                date, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_monthly_report_snapshot(
        self,
        month: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsMonthlyResponse:
        """Returns a UTC monthly whale-activity report snapshot with source_range, completeness, and reconciliation
        metadata.

        Args:
            month: UTC report month in YYYY-MM format. A month that ends before 2024-03-01, the first day report data
                covers, or starts after tomorrow UTC returns 400 bad_request with error.param=month.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Monthly report snapshot

        Raises:
            ApiError: Invalid request parameter. A month that ends before 2024-03-01, the first day report data covers,
                or starts after tomorrow UTC returns 400 bad_request with error.param=month. Missing or invalid API key
                Active Pro subscription required. The key is valid but the account has no active Pro subscription;
                error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The handler did not answer inside the server's 30-second timeout.
                error.code is request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a
                mutation it carries neither, because the request may have completed on the server: check its state
                before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit exceeded. Three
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_monthly_report_snapshot(
                month, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_reports(
        self,
        granularity: GranularityOrStr,
        period: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsResponse:
        """Unified convenience route (#4975) that consolidates the three singular report routes. Dispatches to the exact
        per-granularity cap (daily 50, weekly 100, monthly 200) and date window the legacy
        /api/v1/reports/{daily,weekly,monthly} routes use, so the response body is byte-identical to the matching legacy
        route for the same period. An ISO weekly period is a durable canonical snapshot; an explicit weekly from,to pair
        is an exact ephemeral range limited to 31 inclusive UTC days and never creates a persisted snapshot identity. A
        wider explicit range returns 400 invalid_query. The three legacy routes stay live. Also reachable via the MCP
        get_report selector.

        Args:
            granularity: Report granularity selector.
            period: Period token for the granularity. daily: UTC date YYYY-MM-DD. weekly: ISO week YYYY-WW for a durable
                canonical snapshot, or a from,to YYYY-MM-DD pair for an exact ephemeral range limited to 31 inclusive
                UTC days. A wider explicit range returns 400 invalid_query. monthly: UTC month YYYY-MM. A period that
                ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400
                bad_request with error.param=period.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Daily report snapshot

        Raises:
            ApiError: Invalid request parameter. A weekly explicit from/to range wider than 31 inclusive UTC days
                returns 400 with error.reason=invalid_query. A period that ends before 2024-03-01, the first day report
                data covers, or starts after tomorrow UTC returns 400 bad_request with error.param=period. Missing or
                invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The handler did not answer inside the server's 30-second timeout.
                error.code is request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a
                mutation it carries neither, because the request may have completed on the server: check its state
                before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit exceeded. Three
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. A weekly explicit
                range can return error.reason=read_model_warming when bounded custom-range admission is full and should
                be retried after Retry-After; the other 503 cause is the Redis-backed authenticated rate limiter outage
                cooldown. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_reports(
                granularity, period, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    def get_weekly_report_snapshot(
        self,
        *,
        from_: str | None = None,
        to: str | None = None,
        week: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsWeeklyResponse:
        """Returns a weekly whale-activity report snapshot. Pass an ISO YYYY-WW token for a durable canonical snapshot,
        or an exact from/to UTC range of at most 31 inclusive days for an ephemeral response. The response identifies
        closed ranges as final and current ranges as rolling.

        Args:
            from_: UTC source-range start in YYYY-MM-DD format; required with to. Together with to, selects an exact
                ephemeral range of at most 31 inclusive UTC days. A start after tomorrow UTC returns 400 bad_request
                with error.param=from.
            to: UTC source-range end in YYYY-MM-DD format; required with from. Together with from, selects an exact
                ephemeral range of at most 31 inclusive UTC days. An end before 2024-03-01, the first day report data
                covers, returns 400 bad_request with error.param=to.
            week: ISO week selector in YYYY-WW format; alternative to from/to. Selects a durable canonical snapshot. A
                week that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns
                400 bad_request with error.param=week.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Weekly report snapshot

        Raises:
            ApiError: Invalid request parameter. A weekly explicit from/to range wider than 31 inclusive UTC days
                returns 400 with error.reason=invalid_query. A period that ends before 2024-03-01, the first day report
                data covers, returns 400 bad_request with error.param=week or to; one that starts after tomorrow UTC,
                with error.param=week or from. Missing or invalid API key Active Pro subscription required. The key is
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. A weekly explicit
                range can return error.reason=read_model_warming when bounded custom-range admission is full and should
                be retried after Retry-After; the other 503 cause is the Redis-backed authenticated rate limiter outage
                cooldown. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_weekly_report_snapshot(
                from_=from_, to=to, week=week, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ReportsWithRawResponse:
        return self._with_raw_response


class AsyncReports:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReportsWithRawResponse(client, server, auth)

    async def get_daily_report_snapshot(
        self,
        date: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsDailyResponse:
        """Returns a dated daily whale-activity report snapshot with source_range, snapshot.status, completeness, and
        reconciliation metadata. Report whale volume is local whale-alert activity volume, not provider lifetime trader
        volume.

        Args:
            date: UTC report date in YYYY-MM-DD format, from 2024-03-01 (the first day report data covers) through
                tomorrow UTC. Any other date returns 400 bad_request with error.param=date.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Daily report snapshot

        Raises:
            ApiError: Invalid request parameter. A date before 2024-03-01, the first day report data covers, or after
                tomorrow UTC returns 400 bad_request with error.param=date. Missing or invalid API key Active Pro
                subscription required. The key is valid but the account has no active Pro subscription; error.reason is
                subscription_inactive and error.message names the reactivation URL (https://0xinsider.com/billing).
                Permanent until a person reactivates: no Retry-After, never retry on a schedule. Account access denied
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
            await self._with_raw_response.get_daily_report_snapshot(
                date, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_monthly_report_snapshot(
        self,
        month: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsMonthlyResponse:
        """Returns a UTC monthly whale-activity report snapshot with source_range, completeness, and reconciliation
        metadata.

        Args:
            month: UTC report month in YYYY-MM format. A month that ends before 2024-03-01, the first day report data
                covers, or starts after tomorrow UTC returns 400 bad_request with error.param=month.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Monthly report snapshot

        Raises:
            ApiError: Invalid request parameter. A month that ends before 2024-03-01, the first day report data covers,
                or starts after tomorrow UTC returns 400 bad_request with error.param=month. Missing or invalid API key
                Active Pro subscription required. The key is valid but the account has no active Pro subscription;
                error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The handler did not answer inside the server's 30-second timeout.
                error.code is request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a
                mutation it carries neither, because the request may have completed on the server: check its state
                before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit exceeded. Three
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
                meta.request_id equal to X-Request-Id. Unexpected server error Redis-backed authenticated rate limiter
                unavailable; retry after the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_monthly_report_snapshot(
                month, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_reports(
        self,
        granularity: GranularityOrStr,
        period: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsResponse:
        """Unified convenience route (#4975) that consolidates the three singular report routes. Dispatches to the exact
        per-granularity cap (daily 50, weekly 100, monthly 200) and date window the legacy
        /api/v1/reports/{daily,weekly,monthly} routes use, so the response body is byte-identical to the matching legacy
        route for the same period. An ISO weekly period is a durable canonical snapshot; an explicit weekly from,to pair
        is an exact ephemeral range limited to 31 inclusive UTC days and never creates a persisted snapshot identity. A
        wider explicit range returns 400 invalid_query. The three legacy routes stay live. Also reachable via the MCP
        get_report selector.

        Args:
            granularity: Report granularity selector.
            period: Period token for the granularity. daily: UTC date YYYY-MM-DD. weekly: ISO week YYYY-WW for a durable
                canonical snapshot, or a from,to YYYY-MM-DD pair for an exact ephemeral range limited to 31 inclusive
                UTC days. A wider explicit range returns 400 invalid_query. monthly: UTC month YYYY-MM. A period that
                ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400
                bad_request with error.param=period.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Daily report snapshot

        Raises:
            ApiError: Invalid request parameter. A weekly explicit from/to range wider than 31 inclusive UTC days
                returns 400 with error.reason=invalid_query. A period that ends before 2024-03-01, the first day report
                data covers, or starts after tomorrow UTC returns 400 bad_request with error.param=period. Missing or
                invalid API key Active Pro subscription required. The key is valid but the account has no active Pro
                subscription; error.reason is subscription_inactive and error.message names the reactivation URL
                (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After, never retry on a
                schedule. Account access denied The handler did not answer inside the server's 30-second timeout.
                error.code is request_timeout. On GET and HEAD the response carries Retry-After and error.retry_at; on a
                mutation it carries neither, because the request may have completed on the server: check its state
                before repeating it, and reuse its Idempotency-Key. Account is locked Rate limit exceeded. Three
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. A weekly explicit
                range can return error.reason=read_model_warming when bounded custom-range admission is full and should
                be retried after Retry-After; the other 503 cause is the Redis-backed authenticated rate limiter outage
                cooldown. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_reports(
                granularity, period, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    async def get_weekly_report_snapshot(
        self,
        *,
        from_: str | None = None,
        to: str | None = None,
        week: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1ReportsWeeklyResponse:
        """Returns a weekly whale-activity report snapshot. Pass an ISO YYYY-WW token for a durable canonical snapshot,
        or an exact from/to UTC range of at most 31 inclusive days for an ephemeral response. The response identifies
        closed ranges as final and current ranges as rolling.

        Args:
            from_: UTC source-range start in YYYY-MM-DD format; required with to. Together with to, selects an exact
                ephemeral range of at most 31 inclusive UTC days. A start after tomorrow UTC returns 400 bad_request
                with error.param=from.
            to: UTC source-range end in YYYY-MM-DD format; required with from. Together with from, selects an exact
                ephemeral range of at most 31 inclusive UTC days. An end before 2024-03-01, the first day report data
                covers, returns 400 bad_request with error.param=to.
            week: ISO week selector in YYYY-WW format; alternative to from/to. Selects a durable canonical snapshot. A
                week that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns
                400 bad_request with error.param=week.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Weekly report snapshot

        Raises:
            ApiError: Invalid request parameter. A weekly explicit from/to range wider than 31 inclusive UTC days
                returns 400 with error.reason=invalid_query. A period that ends before 2024-03-01, the first day report
                data covers, returns 400 bad_request with error.param=week or to; one that starts after tomorrow UTC,
                with error.param=week or from. Missing or invalid API key Active Pro subscription required. The key is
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. A weekly explicit
                range can return error.reason=read_model_warming when bounded custom-range admission is full and should
                be retried after Retry-After; the other 503 cause is the Redis-backed authenticated rate limiter outage
                cooldown. ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_weekly_report_snapshot(
                from_=from_, to=to, week=week, x_query_validation=x_query_validation, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReportsWithRawResponse:
        return self._with_raw_response


class ReportsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_daily_report_snapshot(
        self,
        date: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsDailyResponse, GetDailyReportSnapshotErrorBody]:
        """Returns a dated daily whale-activity report snapshot with source_range, snapshot.status, completeness, and
        reconciliation metadata. Report whale volume is local whale-alert activity volume, not provider lifetime trader
        volume.

        Args:
            date: UTC report date in YYYY-MM-DD format, from 2024-03-01 (the first day report data covers) through
                tomorrow UTC. Any other date returns 400 bad_request with error.param=date.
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
            url_template=self._server.default("/api/v1/reports/daily"),
            query_params=[param[str]("date", date)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1ReportsDailyResponse],
            error_mapper=get_daily_report_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_monthly_report_snapshot(
        self,
        month: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsMonthlyResponse, GetMonthlyReportSnapshotErrorBody]:
        """Returns a UTC monthly whale-activity report snapshot with source_range, completeness, and reconciliation
        metadata.

        Args:
            month: UTC report month in YYYY-MM format. A month that ends before 2024-03-01, the first day report data
                covers, or starts after tomorrow UTC returns 400 bad_request with error.param=month.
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
            url_template=self._server.default("/api/v1/reports/monthly"),
            query_params=[param[str]("month", month)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1ReportsMonthlyResponse],
            error_mapper=get_monthly_report_snapshot_error_mapper,
            request_options=request_options,
        )

    def get_reports(
        self,
        granularity: GranularityOrStr,
        period: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsResponse, GetReportsErrorBody]:
        """Unified convenience route (#4975) that consolidates the three singular report routes. Dispatches to the exact
        per-granularity cap (daily 50, weekly 100, monthly 200) and date window the legacy
        /api/v1/reports/{daily,weekly,monthly} routes use, so the response body is byte-identical to the matching legacy
        route for the same period. An ISO weekly period is a durable canonical snapshot; an explicit weekly from,to pair
        is an exact ephemeral range limited to 31 inclusive UTC days and never creates a persisted snapshot identity. A
        wider explicit range returns 400 invalid_query. The three legacy routes stay live. Also reachable via the MCP
        get_report selector.

        Args:
            granularity: Report granularity selector.
            period: Period token for the granularity. daily: UTC date YYYY-MM-DD. weekly: ISO week YYYY-WW for a durable
                canonical snapshot, or a from,to YYYY-MM-DD pair for an exact ephemeral range limited to 31 inclusive
                UTC days. A wider explicit range returns 400 invalid_query. monthly: UTC month YYYY-MM. A period that
                ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400
                bad_request with error.param=period.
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
            url_template=self._server.default("/api/v1/reports"),
            query_params=[param[GranularityOrStr]("granularity", granularity), param[str]("period", period)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1ReportsResponse],
            error_mapper=get_reports_error_mapper,
            request_options=request_options,
        )

    def get_weekly_report_snapshot(
        self,
        *,
        from_: str | None = None,
        to: str | None = None,
        week: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsWeeklyResponse, GetWeeklyReportSnapshotErrorBody]:
        """Returns a weekly whale-activity report snapshot. Pass an ISO YYYY-WW token for a durable canonical snapshot,
        or an exact from/to UTC range of at most 31 inclusive days for an ephemeral response. The response identifies
        closed ranges as final and current ranges as rolling.

        Args:
            from_: UTC source-range start in YYYY-MM-DD format; required with to. Together with to, selects an exact
                ephemeral range of at most 31 inclusive UTC days. A start after tomorrow UTC returns 400 bad_request
                with error.param=from.
            to: UTC source-range end in YYYY-MM-DD format; required with from. Together with from, selects an exact
                ephemeral range of at most 31 inclusive UTC days. An end before 2024-03-01, the first day report data
                covers, returns 400 bad_request with error.param=to.
            week: ISO week selector in YYYY-WW format; alternative to from/to. Selects a durable canonical snapshot. A
                week that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns
                400 bad_request with error.param=week.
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
            url_template=self._server.default("/api/v1/reports/weekly"),
            query_params=[
                param[str | None]("from", from_),
                param[str | None]("to", to),
                param[str | None]("week", week),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1ReportsWeeklyResponse],
            error_mapper=get_weekly_report_snapshot_error_mapper,
            request_options=request_options,
        )


class AsyncReportsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_daily_report_snapshot(
        self,
        date: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsDailyResponse, GetDailyReportSnapshotErrorBody]:
        """Returns a dated daily whale-activity report snapshot with source_range, snapshot.status, completeness, and
        reconciliation metadata. Report whale volume is local whale-alert activity volume, not provider lifetime trader
        volume.

        Args:
            date: UTC report date in YYYY-MM-DD format, from 2024-03-01 (the first day report data covers) through
                tomorrow UTC. Any other date returns 400 bad_request with error.param=date.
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
            url_template=self._server.default("/api/v1/reports/daily"),
            query_params=[param[str]("date", date)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1ReportsDailyResponse],
            error_mapper=get_daily_report_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_monthly_report_snapshot(
        self,
        month: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsMonthlyResponse, GetMonthlyReportSnapshotErrorBody]:
        """Returns a UTC monthly whale-activity report snapshot with source_range, completeness, and reconciliation
        metadata.

        Args:
            month: UTC report month in YYYY-MM format. A month that ends before 2024-03-01, the first day report data
                covers, or starts after tomorrow UTC returns 400 bad_request with error.param=month.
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
            url_template=self._server.default("/api/v1/reports/monthly"),
            query_params=[param[str]("month", month)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1ReportsMonthlyResponse],
            error_mapper=get_monthly_report_snapshot_error_mapper,
            request_options=request_options,
        )

    async def get_reports(
        self,
        granularity: GranularityOrStr,
        period: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsResponse, GetReportsErrorBody]:
        """Unified convenience route (#4975) that consolidates the three singular report routes. Dispatches to the exact
        per-granularity cap (daily 50, weekly 100, monthly 200) and date window the legacy
        /api/v1/reports/{daily,weekly,monthly} routes use, so the response body is byte-identical to the matching legacy
        route for the same period. An ISO weekly period is a durable canonical snapshot; an explicit weekly from,to pair
        is an exact ephemeral range limited to 31 inclusive UTC days and never creates a persisted snapshot identity. A
        wider explicit range returns 400 invalid_query. The three legacy routes stay live. Also reachable via the MCP
        get_report selector.

        Args:
            granularity: Report granularity selector.
            period: Period token for the granularity. daily: UTC date YYYY-MM-DD. weekly: ISO week YYYY-WW for a durable
                canonical snapshot, or a from,to YYYY-MM-DD pair for an exact ephemeral range limited to 31 inclusive
                UTC days. A wider explicit range returns 400 invalid_query. monthly: UTC month YYYY-MM. A period that
                ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400
                bad_request with error.param=period.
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
            url_template=self._server.default("/api/v1/reports"),
            query_params=[param[GranularityOrStr]("granularity", granularity), param[str]("period", period)],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1ReportsResponse],
            error_mapper=get_reports_error_mapper,
            request_options=request_options,
        )

    async def get_weekly_report_snapshot(
        self,
        *,
        from_: str | None = None,
        to: str | None = None,
        week: str | None = None,
        x_query_validation: XQueryValidationOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1ReportsWeeklyResponse, GetWeeklyReportSnapshotErrorBody]:
        """Returns a weekly whale-activity report snapshot. Pass an ISO YYYY-WW token for a durable canonical snapshot,
        or an exact from/to UTC range of at most 31 inclusive days for an ephemeral response. The response identifies
        closed ranges as final and current ranges as rolling.

        Args:
            from_: UTC source-range start in YYYY-MM-DD format; required with to. Together with to, selects an exact
                ephemeral range of at most 31 inclusive UTC days. A start after tomorrow UTC returns 400 bad_request
                with error.param=from.
            to: UTC source-range end in YYYY-MM-DD format; required with from. Together with from, selects an exact
                ephemeral range of at most 31 inclusive UTC days. An end before 2024-03-01, the first day report data
                covers, returns 400 bad_request with error.param=to.
            week: ISO week selector in YYYY-WW format; alternative to from/to. Selects a durable canonical snapshot. A
                week that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns
                400 bad_request with error.param=week.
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
            url_template=self._server.default("/api/v1/reports/weekly"),
            query_params=[
                param[str | None]("from", from_),
                param[str | None]("to", to),
                param[str | None]("week", week),
            ],
            headers=[param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation)],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1ReportsWeeklyResponse],
            error_mapper=get_weekly_report_snapshot_error_mapper,
            request_options=request_options,
        )
