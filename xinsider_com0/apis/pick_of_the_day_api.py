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
from ..errors.get_pick_of_the_day_archive_error import (
    GetPickOfTheDayArchiveErrorBody,
    get_pick_of_the_day_archive_error_mapper,
)
from ..errors.get_pick_of_the_day_error import GetPickOfTheDayErrorBody, get_pick_of_the_day_error_mapper
from ..errors.get_pick_of_the_day_ledger_entry_error import (
    GetPickOfTheDayLedgerEntryErrorBody,
    get_pick_of_the_day_ledger_entry_error_mapper,
)
from ..errors.get_pick_of_the_day_ledger_error import (
    GetPickOfTheDayLedgerErrorBody,
    get_pick_of_the_day_ledger_error_mapper,
)
from ..models.api_v1_pick_of_the_day_archive_response import ApiV1PickOfTheDayArchiveResponse
from ..models.api_v1_pick_of_the_day_ledger_response import ApiV1PickOfTheDayLedgerResponse
from ..models.api_v1_pick_of_the_day_ledger_response_get_pick_of_the_day_ledger_entry import (
    ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry,
)
from ..models.api_v1_pick_of_the_day_response import ApiV1PickOfTheDayResponse
from ..models.enums.x_query_validation import XQueryValidationOrStr
from ..server.server import Server


class PickOfTheDayApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PickOfTheDayApiWithRawResponse(client, server, auth)

    def get_pick_of_the_day(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayResponse:
        """Returns entitled published picks for the current product day. Pro includes five selections in total: the
        designated free selection and the first four non-free selections in publication order. Max opens every available
        selection, up to twenty-five. A day can include multiple selections from the same game. Same-game picks share
        exposure and need not be independent; retain each ``pick_id`` instead of deduplicating by game. Both read
        resolved picks. Publication prices and backing are frozen; a prior day never appears here, so use the archive.

        Stable ``pick_id`` values identify selections. ``publication_order`` describes presentation and
        ``is_free_selection`` describes access; neither is a quality rating. Standing selections retain their identity,
        slot, and release schedule. Later additions fill available slots. Historical IDs, order, and proof bytes remain
        unchanged.

        Unauthorized unresolved selections appear only as identity-free ``locked_picks`` containing ``pick_rank`` and
        ``required_tier``. When only locked selections are published, HTTP 200 carries ``state=none``, ``picks=[]``,
        ``pick_count=0``, and an Upgrade to Max message. Proof warming applies only to entitled picks.

        ``scheduled_picks`` contains only entitled slots and retains required ``release_at`` and ``kickoff``.
        Unauthorized scheduled selections expose no game identity or release time.

        When no active pick is available, including after cancelled recommendations are withdrawn, HTTP 404 carries
        ``error.code="not_found"`` and ``error.reason="pick_not_released"``. Branch on the reason and schedule one
        request using ``Retry-After`` or ``error.retry_at`` instead of polling. This advisory retry does not reveal an
        unauthorized game's release time.

        Final sporting scores are retained for resolved picks after the event is confirmed ended and both sides have
        verified scores. A result without a verified final stays unavailable; a win/loss outcome alone does not
        establish a sporting score. Existing sports_context fields and return calculations are unchanged.

        Withdrawn picks are excluded from current and dated recommendations, the archive, and its statistics, even after
        market settlement. The public ledger retains every published commitment under its original identity and proof
        bytes. Provider settlement still determines the recorded result. Request and response fields are unchanged.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Today's entitled Pick of the Day slate, or an identity-free locked response when no entitled picks are
            published.

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied No Pick of the Day is published for the current product
                day, which uses America/New_York. Explicitly scheduled selections retain their returned release time.
                The body carries error.code="not_found", error.reason="pick_not_released", and error.retry_at (RFC3339,
                always in the future); the response also sets Retry-After. Branch on the reason and schedule the next
                request from the returned retry guidance instead of polling. The handler did not answer inside the
                server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. On this route a 503
                has TWO distinct causes; branch on error.reason. (1) error.reason="read_model_warming": the requested
                endpoint cannot serve its read model yet. Exact causes are endpoint-specific and can include a cold or
                contended refresh or a dependency that prevented refresh; consult that endpoint's contract and do not
                infer dependency health from this shared reason. This is endpoint-local unavailability, not rate
                limiting: retry only this route after Retry-After (or error.retry_at), and do not feed it into a
                rate-limit backoff shared with other endpoints. (2) no error.reason: the Redis-backed authenticated rate
                limiter is unavailable and the middleware failed closed; Retry-After is the seconds until it probes
                Redis again. Both carry error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be
                split per cause) and X-Request-Id -- which is why error.reason, not error.code, is the discriminator.
                ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_pick_of_the_day(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def get_pick_of_the_day_archive(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayArchiveResponse:
        """Returns published picks that have not been withdrawn, with their outcome, modeled return, unit score,
        closing-line value, and cumulative record. Resolved game details and results are public. For unauthorized
        unresolved selections, game identity, category, image, publication time, and backed facts are omitted;
        ``required_tier`` and ``backed_side_locked`` provide an upgrade action. Pro includes the designated free
        selection and the first four non-free selections in publication order, five in total. Max opens every available
        selection, up to twenty-five.

        Stable ``pick_id`` values identify selections. Historical picks retain their original IDs, order, and proof
        bytes. ``publication_order`` describes presentation and ``is_free_selection`` records access designation;
        neither is a quality rating. New selections use a neutral presentation order, while standing selections retain
        their identity, slot, and release schedule.

        Each row carries measured CLV or the reason it was not measured. Coverage is the share of resolved picks
        published before kickoff that have measured CLV. A post-kickoff publication is ``not_applicable``.

        Withdrawn recommendations are excluded from archive rows, daily counts, and all track-record statistics,
        including CLV, financial aggregates, and the cumulative series. Later market settlement does not restore them to
        the archive. The public ledger retains every published commitment under its original pick_id and proof bytes.
        Request and response fields are unchanged.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pick of the Day track record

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
            self._with_raw_response.get_pick_of_the_day_archive(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def get_pick_of_the_day_ledger(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayLedgerResponse:
        """Returns the pre-game commitment for every published pick, so the public track record can be checked by
        someone who was not watching when the pick dropped.

        One entry per (pick_date, pick_rank), ascending by pick_date then pick_rank, in one of three states. ``sealed``
        is an unresolved pick: the hash, the algorithm, the seal instant, and nothing that states a side or a price.
        ``opened`` is a settled pick: the nonce and the exact canonical payload the hash was taken over. ``uncommitted``
        is a pick with no commitment -- published before the scheme existed, or one that reached kickoff unsealed --
        named rather than omitted.

        To verify an opened entry: serialize nothing. Take the bytes of the ``payload`` object exactly as received,
        append the ``commitment_nonce`` decoded from hex, and sha256 the result; it equals ``commitment_hash``. The
        payload is canonical JSON -- keys sorted by UTF-8 byte value, no insignificant whitespace, decimals as strings
        at full stored precision, timestamps whole-second UTC with a literal Z -- and it is served byte for byte as it
        was hashed.

        This is a proof contract, not the archive's display contract: nothing here is formatted for rendering, so an
        entry changes only when the pick does. Unresolved ledger entries omit game identity and kickoff; sealed_at
        remains public commitment provenance. A commitment is never written after kickoff and never rewritten by an
        outcome correction; ``resolved_at`` moving under an unchanged ``commitment_hash`` is a corrected market
        re-mapping an already-settled pick.

        Withdrawal from current recommendations or the product archive does not remove a published ledger entry. The
        ledger retains every published commitment under its original identity and proof bytes; canonical market
        settlement still determines the recorded result.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pick of the Day commitment ledger

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id. Integrity
                refusal: a ledger row failed a consistency check, for example a pending pick that arrived carrying a
                column that must stay withheld until it settles. The whole response is refused and the row logged,
                rather than publishing a partial or unsafe record; the body carries a generic message. A database
                connection failure answers 503 instead. Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_pick_of_the_day_ledger(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    def get_pick_of_the_day_ledger_entry(
        self,
        pick_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry:
        """Public read of one published pick by its stable decimal-string pick_id. Same proof gating, canonical bytes,
        ETag and integrity failures as the ledger. Invalid ids return 400; absent or unpublished picks return 404.
        Withdrawal from recommendations or the archive does not remove a published ledger entry.

        Args:
            pick_id: Stable positive pick row id as canonical decimal text.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pick of the Day commitment ledger

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id. Integrity
                refusal: a ledger row failed a consistency check, for example a pending pick that arrived carrying a
                column that must stay withheld until it settles. The whole response is refused and the row logged,
                rather than publishing a partial or unsafe record; the body carries a generic message. A database
                connection failure answers 503 instead. Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown Invalid canonical positive decimal pick_id Absent or unpublished stable
                pick id ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_pick_of_the_day_ledger_entry(
                pick_id,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PickOfTheDayApiWithRawResponse:
        return self._with_raw_response


class AsyncPickOfTheDayApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPickOfTheDayApiWithRawResponse(client, server, auth)

    async def get_pick_of_the_day(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayResponse:
        """Returns entitled published picks for the current product day. Pro includes five selections in total: the
        designated free selection and the first four non-free selections in publication order. Max opens every available
        selection, up to twenty-five. A day can include multiple selections from the same game. Same-game picks share
        exposure and need not be independent; retain each ``pick_id`` instead of deduplicating by game. Both read
        resolved picks. Publication prices and backing are frozen; a prior day never appears here, so use the archive.

        Stable ``pick_id`` values identify selections. ``publication_order`` describes presentation and
        ``is_free_selection`` describes access; neither is a quality rating. Standing selections retain their identity,
        slot, and release schedule. Later additions fill available slots. Historical IDs, order, and proof bytes remain
        unchanged.

        Unauthorized unresolved selections appear only as identity-free ``locked_picks`` containing ``pick_rank`` and
        ``required_tier``. When only locked selections are published, HTTP 200 carries ``state=none``, ``picks=[]``,
        ``pick_count=0``, and an Upgrade to Max message. Proof warming applies only to entitled picks.

        ``scheduled_picks`` contains only entitled slots and retains required ``release_at`` and ``kickoff``.
        Unauthorized scheduled selections expose no game identity or release time.

        When no active pick is available, including after cancelled recommendations are withdrawn, HTTP 404 carries
        ``error.code="not_found"`` and ``error.reason="pick_not_released"``. Branch on the reason and schedule one
        request using ``Retry-After`` or ``error.retry_at`` instead of polling. This advisory retry does not reveal an
        unauthorized game's release time.

        Final sporting scores are retained for resolved picks after the event is confirmed ended and both sides have
        verified scores. A result without a verified final stays unavailable; a win/loss outcome alone does not
        establish a sporting score. Existing sports_context fields and return calculations are unchanged.

        Withdrawn picks are excluded from current and dated recommendations, the archive, and its statistics, even after
        market settlement. The public ledger retains every published commitment under its original identity and proof
        bytes. Provider settlement still determines the recorded result. Request and response fields are unchanged.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Today's entitled Pick of the Day slate, or an identity-free locked response when no entitled picks are
            published.

        Raises:
            ApiError: Missing or invalid API key Active Pro subscription required. The key is valid but the account has
                no active Pro subscription; error.reason is subscription_inactive and error.message names the
                reactivation URL (https://0xinsider.com/billing). Permanent until a person reactivates: no Retry-After,
                never retry on a schedule. Account access denied No Pick of the Day is published for the current product
                day, which uses America/New_York. Explicitly scheduled selections retain their returned release time.
                The body carries error.code="not_found", error.reason="pick_not_released", and error.retry_at (RFC3339,
                always in the future); the response also sets Retry-After. Branch on the reason and schedule the next
                request from the returned retry guidance instead of polling. The handler did not answer inside the
                server's 30-second timeout. error.code is request_timeout. On GET and HEAD the response carries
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
                meta.request_id equal to X-Request-Id. Unexpected server error Service unavailable. On this route a 503
                has TWO distinct causes; branch on error.reason. (1) error.reason="read_model_warming": the requested
                endpoint cannot serve its read model yet. Exact causes are endpoint-specific and can include a cold or
                contended refresh or a dependency that prevented refresh; consult that endpoint's contract and do not
                infer dependency health from this shared reason. This is endpoint-local unavailability, not rate
                limiting: retry only this route after Retry-After (or error.retry_at), and do not feed it into a
                rate-limit backoff shared with other endpoints. (2) no error.reason: the Redis-backed authenticated rate
                limiter is unavailable and the middleware failed closed; Retry-After is the seconds until it probes
                Redis again. Both carry error.code="rate_limit_unavailable" (a FROZEN contract value, so it cannot be
                split per cause) and X-Request-Id -- which is why error.reason, not error.code, is the discriminator.
                ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_pick_of_the_day(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def get_pick_of_the_day_archive(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayArchiveResponse:
        """Returns published picks that have not been withdrawn, with their outcome, modeled return, unit score,
        closing-line value, and cumulative record. Resolved game details and results are public. For unauthorized
        unresolved selections, game identity, category, image, publication time, and backed facts are omitted;
        ``required_tier`` and ``backed_side_locked`` provide an upgrade action. Pro includes the designated free
        selection and the first four non-free selections in publication order, five in total. Max opens every available
        selection, up to twenty-five.

        Stable ``pick_id`` values identify selections. Historical picks retain their original IDs, order, and proof
        bytes. ``publication_order`` describes presentation and ``is_free_selection`` records access designation;
        neither is a quality rating. New selections use a neutral presentation order, while standing selections retain
        their identity, slot, and release schedule.

        Each row carries measured CLV or the reason it was not measured. Coverage is the share of resolved picks
        published before kickoff that have measured CLV. A post-kickoff publication is ``not_applicable``.

        Withdrawn recommendations are excluded from archive rows, daily counts, and all track-record statistics,
        including CLV, financial aggregates, and the cumulative series. Later market settlement does not restore them to
        the archive. The public ledger retains every published commitment under its original pick_id and proof bytes.
        Request and response fields are unchanged.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pick of the Day track record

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
            await self._with_raw_response.get_pick_of_the_day_archive(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def get_pick_of_the_day_ledger(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayLedgerResponse:
        """Returns the pre-game commitment for every published pick, so the public track record can be checked by
        someone who was not watching when the pick dropped.

        One entry per (pick_date, pick_rank), ascending by pick_date then pick_rank, in one of three states. ``sealed``
        is an unresolved pick: the hash, the algorithm, the seal instant, and nothing that states a side or a price.
        ``opened`` is a settled pick: the nonce and the exact canonical payload the hash was taken over. ``uncommitted``
        is a pick with no commitment -- published before the scheme existed, or one that reached kickoff unsealed --
        named rather than omitted.

        To verify an opened entry: serialize nothing. Take the bytes of the ``payload`` object exactly as received,
        append the ``commitment_nonce`` decoded from hex, and sha256 the result; it equals ``commitment_hash``. The
        payload is canonical JSON -- keys sorted by UTF-8 byte value, no insignificant whitespace, decimals as strings
        at full stored precision, timestamps whole-second UTC with a literal Z -- and it is served byte for byte as it
        was hashed.

        This is a proof contract, not the archive's display contract: nothing here is formatted for rendering, so an
        entry changes only when the pick does. Unresolved ledger entries omit game identity and kickoff; sealed_at
        remains public commitment provenance. A commitment is never written after kickoff and never rewritten by an
        outcome correction; ``resolved_at`` moving under an unchanged ``commitment_hash`` is a corrected market
        re-mapping an already-settled pick.

        Withdrawal from current recommendations or the product archive does not remove a published ledger entry. The
        ledger retains every published commitment under its original identity and proof bytes; canonical market
        settlement still determines the recorded result.

        Args:
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pick of the Day commitment ledger

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id. Integrity
                refusal: a ledger row failed a consistency check, for example a pending pick that arrived carrying a
                column that must stay withheld until it settles. The whole response is refused and the row logged,
                rather than publishing a partial or unsafe record; the body carries a generic message. A database
                connection failure answers 503 instead. Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_pick_of_the_day_ledger(
                x_query_validation=x_query_validation, if_none_match=if_none_match, request_options=request_options
            ),
        )

    async def get_pick_of_the_day_ledger_entry(
        self,
        pick_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry:
        """Public read of one published pick by its stable decimal-string pick_id. Same proof gating, canonical bytes,
        ETag and integrity failures as the ledger. Invalid ids return 400; absent or unpublished picks return 404.
        Withdrawal from recommendations or the archive does not remove a published ledger entry.

        Args:
            pick_id: Stable positive pick row id as canonical decimal text.
            x_query_validation: Opt into strict query-name validation. The default is compatible: unknown names are
                ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with
                error.reason unknown_query_parameter before the handler runs, including when its percent escape is
                incomplete.
            if_none_match: Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with
                an empty body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Pick of the Day commitment ledger

        Raises:
            ApiError: The handler did not answer inside the server's 30-second timeout. error.code is request_timeout.
                On GET and HEAD the response carries Retry-After and error.retry_at; on a mutation it carries neither,
                because the request may have completed on the server: check its state before repeating it, and reuse its
                Idempotency-Key. Rate limit exceeded. Three independent budgets. (1) 100 requests/minute per user on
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
                cooldown. Every 429 is the standard error envelope with meta.request_id equal to X-Request-Id. Integrity
                refusal: a ledger row failed a consistency check, for example a pending pick that arrived carrying a
                column that must stay withheld until it settles. The whole response is refused and the row logged,
                rather than publishing a partial or unsafe record; the body carries a generic message. A database
                connection failure answers 503 instead. Redis-backed authenticated rate limiter unavailable; retry after
                the per-process outage cooldown Invalid canonical positive decimal pick_id Absent or unpublished stable
                pick id ``error`` is ``ApiErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_pick_of_the_day_ledger_entry(
                pick_id,
                x_query_validation=x_query_validation,
                if_none_match=if_none_match,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPickOfTheDayApiWithRawResponse:
        return self._with_raw_response


class PickOfTheDayApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_pick_of_the_day(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayResponse, GetPickOfTheDayErrorBody]:
        """Returns entitled published picks for the current product day. Pro includes five selections in total: the
        designated free selection and the first four non-free selections in publication order. Max opens every available
        selection, up to twenty-five. A day can include multiple selections from the same game. Same-game picks share
        exposure and need not be independent; retain each ``pick_id`` instead of deduplicating by game. Both read
        resolved picks. Publication prices and backing are frozen; a prior day never appears here, so use the archive.

        Stable ``pick_id`` values identify selections. ``publication_order`` describes presentation and
        ``is_free_selection`` describes access; neither is a quality rating. Standing selections retain their identity,
        slot, and release schedule. Later additions fill available slots. Historical IDs, order, and proof bytes remain
        unchanged.

        Unauthorized unresolved selections appear only as identity-free ``locked_picks`` containing ``pick_rank`` and
        ``required_tier``. When only locked selections are published, HTTP 200 carries ``state=none``, ``picks=[]``,
        ``pick_count=0``, and an Upgrade to Max message. Proof warming applies only to entitled picks.

        ``scheduled_picks`` contains only entitled slots and retains required ``release_at`` and ``kickoff``.
        Unauthorized scheduled selections expose no game identity or release time.

        When no active pick is available, including after cancelled recommendations are withdrawn, HTTP 404 carries
        ``error.code="not_found"`` and ``error.reason="pick_not_released"``. Branch on the reason and schedule one
        request using ``Retry-After`` or ``error.retry_at`` instead of polling. This advisory retry does not reveal an
        unauthorized game's release time.

        Final sporting scores are retained for resolved picks after the event is confirmed ended and both sides have
        verified scores. A result without a verified final stays unavailable; a win/loss outcome alone does not
        establish a sporting score. Existing sports_context fields and return calculations are unchanged.

        Withdrawn picks are excluded from current and dated recommendations, the archive, and its statistics, even after
        market settlement. The public ledger retains every published commitment under its original identity and proof
        bytes. Provider settlement still determines the recorded result. Request and response fields are unchanged.

        Args:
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
            url_template=self._server.default("/api/v1/pick-of-the-day"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1PickOfTheDayResponse],
            error_mapper=get_pick_of_the_day_error_mapper,
            request_options=request_options,
        )

    def get_pick_of_the_day_archive(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayArchiveResponse, GetPickOfTheDayArchiveErrorBody]:
        """Returns published picks that have not been withdrawn, with their outcome, modeled return, unit score,
        closing-line value, and cumulative record. Resolved game details and results are public. For unauthorized
        unresolved selections, game identity, category, image, publication time, and backed facts are omitted;
        ``required_tier`` and ``backed_side_locked`` provide an upgrade action. Pro includes the designated free
        selection and the first four non-free selections in publication order, five in total. Max opens every available
        selection, up to twenty-five.

        Stable ``pick_id`` values identify selections. Historical picks retain their original IDs, order, and proof
        bytes. ``publication_order`` describes presentation and ``is_free_selection`` records access designation;
        neither is a quality rating. New selections use a neutral presentation order, while standing selections retain
        their identity, slot, and release schedule.

        Each row carries measured CLV or the reason it was not measured. Coverage is the share of resolved picks
        published before kickoff that have measured CLV. A post-kickoff publication is ``not_applicable``.

        Withdrawn recommendations are excluded from archive rows, daily counts, and all track-record statistics,
        including CLV, financial aggregates, and the cumulative series. Later market settlement does not restore them to
        the archive. The public ledger retains every published commitment under its original pick_id and proof bytes.
        Request and response fields are unchanged.

        Args:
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
            url_template=self._server.default("/api/v1/pick-of-the-day/archive"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=json_decoder[ApiV1PickOfTheDayArchiveResponse],
            error_mapper=get_pick_of_the_day_archive_error_mapper,
            request_options=request_options,
        )

    def get_pick_of_the_day_ledger(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayLedgerResponse, GetPickOfTheDayLedgerErrorBody]:
        """Returns the pre-game commitment for every published pick, so the public track record can be checked by
        someone who was not watching when the pick dropped.

        One entry per (pick_date, pick_rank), ascending by pick_date then pick_rank, in one of three states. ``sealed``
        is an unresolved pick: the hash, the algorithm, the seal instant, and nothing that states a side or a price.
        ``opened`` is a settled pick: the nonce and the exact canonical payload the hash was taken over. ``uncommitted``
        is a pick with no commitment -- published before the scheme existed, or one that reached kickoff unsealed --
        named rather than omitted.

        To verify an opened entry: serialize nothing. Take the bytes of the ``payload`` object exactly as received,
        append the ``commitment_nonce`` decoded from hex, and sha256 the result; it equals ``commitment_hash``. The
        payload is canonical JSON -- keys sorted by UTF-8 byte value, no insignificant whitespace, decimals as strings
        at full stored precision, timestamps whole-second UTC with a literal Z -- and it is served byte for byte as it
        was hashed.

        This is a proof contract, not the archive's display contract: nothing here is formatted for rendering, so an
        entry changes only when the pick does. Unresolved ledger entries omit game identity and kickoff; sealed_at
        remains public commitment provenance. A commitment is never written after kickoff and never rewritten by an
        outcome correction; ``resolved_at`` moving under an unchanged ``commitment_hash`` is a corrected market
        re-mapping an already-settled pick.

        Withdrawal from current recommendations or the product archive does not remove a published ledger entry. The
        ledger retains every published commitment under its original identity and proof bytes; canonical market
        settlement still determines the recorded result.

        Args:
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
            url_template=self._server.default("/api/v1/pick-of-the-day/ledger"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            decoder=json_decoder[ApiV1PickOfTheDayLedgerResponse],
            error_mapper=get_pick_of_the_day_ledger_error_mapper,
            request_options=request_options,
        )

    def get_pick_of_the_day_ledger_entry(
        self,
        pick_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry, GetPickOfTheDayLedgerEntryErrorBody]:
        """Public read of one published pick by its stable decimal-string pick_id. Same proof gating, canonical bytes,
        ETag and integrity failures as the ledger. Invalid ids return 400; absent or unpublished picks return 404.
        Withdrawal from recommendations or the archive does not remove a published ledger entry.

        Args:
            pick_id: Stable positive pick row id as canonical decimal text.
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
            url_template=self._server.default("/api/v1/pick-of-the-day/ledger/{pick_id}"),
            path_params=[param[str]("pick_id", pick_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            decoder=json_decoder[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry],
            error_mapper=get_pick_of_the_day_ledger_entry_error_mapper,
            request_options=request_options,
        )


class AsyncPickOfTheDayApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_pick_of_the_day(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayResponse, GetPickOfTheDayErrorBody]:
        """Returns entitled published picks for the current product day. Pro includes five selections in total: the
        designated free selection and the first four non-free selections in publication order. Max opens every available
        selection, up to twenty-five. A day can include multiple selections from the same game. Same-game picks share
        exposure and need not be independent; retain each ``pick_id`` instead of deduplicating by game. Both read
        resolved picks. Publication prices and backing are frozen; a prior day never appears here, so use the archive.

        Stable ``pick_id`` values identify selections. ``publication_order`` describes presentation and
        ``is_free_selection`` describes access; neither is a quality rating. Standing selections retain their identity,
        slot, and release schedule. Later additions fill available slots. Historical IDs, order, and proof bytes remain
        unchanged.

        Unauthorized unresolved selections appear only as identity-free ``locked_picks`` containing ``pick_rank`` and
        ``required_tier``. When only locked selections are published, HTTP 200 carries ``state=none``, ``picks=[]``,
        ``pick_count=0``, and an Upgrade to Max message. Proof warming applies only to entitled picks.

        ``scheduled_picks`` contains only entitled slots and retains required ``release_at`` and ``kickoff``.
        Unauthorized scheduled selections expose no game identity or release time.

        When no active pick is available, including after cancelled recommendations are withdrawn, HTTP 404 carries
        ``error.code="not_found"`` and ``error.reason="pick_not_released"``. Branch on the reason and schedule one
        request using ``Retry-After`` or ``error.retry_at`` instead of polling. This advisory retry does not reveal an
        unauthorized game's release time.

        Final sporting scores are retained for resolved picks after the event is confirmed ended and both sides have
        verified scores. A result without a verified final stays unavailable; a win/loss outcome alone does not
        establish a sporting score. Existing sports_context fields and return calculations are unchanged.

        Withdrawn picks are excluded from current and dated recommendations, the archive, and its statistics, even after
        market settlement. The public ledger retains every published commitment under its original identity and proof
        bytes. Provider settlement still determines the recorded result. Request and response fields are unchanged.

        Args:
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
            url_template=self._server.default("/api/v1/pick-of-the-day"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1PickOfTheDayResponse],
            error_mapper=get_pick_of_the_day_error_mapper,
            request_options=request_options,
        )

    async def get_pick_of_the_day_archive(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayArchiveResponse, GetPickOfTheDayArchiveErrorBody]:
        """Returns published picks that have not been withdrawn, with their outcome, modeled return, unit score,
        closing-line value, and cumulative record. Resolved game details and results are public. For unauthorized
        unresolved selections, game identity, category, image, publication time, and backed facts are omitted;
        ``required_tier`` and ``backed_side_locked`` provide an upgrade action. Pro includes the designated free
        selection and the first four non-free selections in publication order, five in total. Max opens every available
        selection, up to twenty-five.

        Stable ``pick_id`` values identify selections. Historical picks retain their original IDs, order, and proof
        bytes. ``publication_order`` describes presentation and ``is_free_selection`` records access designation;
        neither is a quality rating. New selections use a neutral presentation order, while standing selections retain
        their identity, slot, and release schedule.

        Each row carries measured CLV or the reason it was not measured. Coverage is the share of resolved picks
        published before kickoff that have measured CLV. A post-kickoff publication is ``not_applicable``.

        Withdrawn recommendations are excluded from archive rows, daily counts, and all track-record statistics,
        including CLV, financial aggregates, and the cumulative series. Later market settlement does not restore them to
        the archive. The public ledger retains every published commitment under its original pick_id and proof bytes.
        Request and response fields are unchanged.

        Args:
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
            url_template=self._server.default("/api/v1/pick-of-the-day/archive"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            auth_scheme=AsyncAnySchemes(self._auth.bearer_auth, self._auth.oauth2),
            decoder=async_json_decoder[ApiV1PickOfTheDayArchiveResponse],
            error_mapper=get_pick_of_the_day_archive_error_mapper,
            request_options=request_options,
        )

    async def get_pick_of_the_day_ledger(
        self,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayLedgerResponse, GetPickOfTheDayLedgerErrorBody]:
        """Returns the pre-game commitment for every published pick, so the public track record can be checked by
        someone who was not watching when the pick dropped.

        One entry per (pick_date, pick_rank), ascending by pick_date then pick_rank, in one of three states. ``sealed``
        is an unresolved pick: the hash, the algorithm, the seal instant, and nothing that states a side or a price.
        ``opened`` is a settled pick: the nonce and the exact canonical payload the hash was taken over. ``uncommitted``
        is a pick with no commitment -- published before the scheme existed, or one that reached kickoff unsealed --
        named rather than omitted.

        To verify an opened entry: serialize nothing. Take the bytes of the ``payload`` object exactly as received,
        append the ``commitment_nonce`` decoded from hex, and sha256 the result; it equals ``commitment_hash``. The
        payload is canonical JSON -- keys sorted by UTF-8 byte value, no insignificant whitespace, decimals as strings
        at full stored precision, timestamps whole-second UTC with a literal Z -- and it is served byte for byte as it
        was hashed.

        This is a proof contract, not the archive's display contract: nothing here is formatted for rendering, so an
        entry changes only when the pick does. Unresolved ledger entries omit game identity and kickoff; sealed_at
        remains public commitment provenance. A commitment is never written after kickoff and never rewritten by an
        outcome correction; ``resolved_at`` moving under an unchanged ``commitment_hash`` is a corrected market
        re-mapping an already-settled pick.

        Withdrawal from current recommendations or the product archive does not remove a published ledger entry. The
        ledger retains every published commitment under its original identity and proof bytes; canonical market
        settlement still determines the recorded result.

        Args:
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
            url_template=self._server.default("/api/v1/pick-of-the-day/ledger"),
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            decoder=async_json_decoder[ApiV1PickOfTheDayLedgerResponse],
            error_mapper=get_pick_of_the_day_ledger_error_mapper,
            request_options=request_options,
        )

    async def get_pick_of_the_day_ledger_entry(
        self,
        pick_id: str,
        *,
        x_query_validation: XQueryValidationOrStr | None = None,
        if_none_match: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry, GetPickOfTheDayLedgerEntryErrorBody]:
        """Public read of one published pick by its stable decimal-string pick_id. Same proof gating, canonical bytes,
        ETag and integrity failures as the ledger. Invalid ids return 400; absent or unpublished picks return 404.
        Withdrawal from recommendations or the archive does not remove a published ledger entry.

        Args:
            pick_id: Stable positive pick row id as canonical decimal text.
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
            url_template=self._server.default("/api/v1/pick-of-the-day/ledger/{pick_id}"),
            path_params=[param[str]("pick_id", pick_id)],
            headers=[
                param[XQueryValidationOrStr | None]("X-Query-Validation", x_query_validation),
                param[str | None]("If-None-Match", if_none_match),
            ],
            decoder=async_json_decoder[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry],
            error_mapper=get_pick_of_the_day_ledger_entry_error_mapper,
            request_options=request_options,
        )
