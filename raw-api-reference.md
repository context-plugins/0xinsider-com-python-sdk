# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [XinsiderCom0Client](xinsider_com0/client.py)

## Account

> Source: [Account](xinsider_com0/apis/account.py)

<details>
<summary><code>def get_account_identity(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AccountIdentity, GetAccountIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns caller-owned account and credential IDs, credential validity, paid-data entitlement and approved scopes. Null scopes mean full legacy developer-key access. Valid credentials can use this control-plane diagnostic path after paid access lapses; data routes still require active paid access. OAuth grants and named integration keys need read scope. Does not return credentials, payment details or personal contact details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_account_identity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccountIdentity
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountIdentityErrorBody
```

**Async**

```python
result = await async_client.account.with_raw_response.get_account_identity()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AccountIdentity
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[AccountIdentity](xinsider_com0/models/account_identity.py), [GetAccountIdentityErrorBody](xinsider_com0/errors/get_account_identity_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AccountIdentity](xinsider_com0/models/account_identity.py)</code> -- Authenticated account and credential identity.

**On `Failure`**: `error` is <code>[GetAccountIdentityErrorBody](xinsider_com0/errors/get_account_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Combos

> Source: [Combos](xinsider_com0/apis/combos.py)

<details>
<summary><code>def get_combo(condition_id: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ComboResponse, GetComboErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one Polymarket combo with its legs, conjunction result, all-time trade totals, newest 100 taker fills, lifecycle totals, and ingest coverage. Requires an active Pro or Max API key. Detail retains execution history above the listing price cap. A malformed combo ID returns 400; an unknown well-formed ID returns 404. A combo with a leg outside sports and esports returns 404 not_found with error.reason=market_out_of_scope (#27449). Null lifecycle or missing leg facts remain unknown.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.combos.with_raw_response.get_combo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ComboResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComboErrorBody
```

**Async**

```python
result = await async_client.combos.with_raw_response.get_combo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ComboResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComboErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Combo identifier: 0x followed by 62 lowercase hex characters. This differs from a binary market condition ID. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | ETag from a prior response; a matching representation returns 304.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ComboResponse](xinsider_com0/models/combo_response.py), [GetComboErrorBody](xinsider_com0/errors/get_combo_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ComboResponse](xinsider_com0/models/combo_response.py)</code> -- Get combo detail

**On `Failure`**: `error` is <code>[GetComboErrorBody](xinsider_com0/errors/get_combo_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_combos_summary(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CombosSummaryResponse, GetCombosSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the stored count of traded combos whose YES conjunction remains pending, with its computation timestamp. Sports and esports only (#27449): a combo with a leg outside them is not counted. Requires an active Pro or Max API key. The count is refreshed by the ingest owner at most every five minutes and cached for 60 seconds. A null live value is unknown, never zero.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.combos.with_raw_response.get_combos_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CombosSummaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCombosSummaryErrorBody
```

**Async**

```python
result = await async_client.combos.with_raw_response.get_combos_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CombosSummaryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCombosSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | ETag from a prior response; a matching representation returns 304.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[CombosSummaryResponse](xinsider_com0/models/combos_summary_response.py), [GetCombosSummaryErrorBody](xinsider_com0/errors/get_combos_summary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CombosSummaryResponse](xinsider_com0/models/combos_summary_response.py)</code> -- Get live combo count

**On `Failure`**: `error` is <code>[GetCombosSummaryErrorBody](xinsider_com0/errors/get_combos_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_combo_fills(*, result: str | None = None, legs: str | None = None, min_stake: int | None = 0, min_multiplier: int | None = 0, grades: str | None = None, sports: str | None = None, sort: SortOrStr | None = Sort.RECENT, window: WindowOrStr | None = None, limit: int | None = 50, cursor: str | None = None, offset: int | None = 0, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ComboFillsResponse, ListComboFillsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns live Polymarket combo taker fills with exact decimal-string economics, wallet identities, grades, legs, conjunction results, and ingest coverage. Requires an active Pro or Max API key. Listing includes executions with price at most 0.95; use combo detail for complete history. Sports and esports only (#27449): a fill is listed only when every leg of its combo is a sports or esports market; a combo with a leg on any other market never appears, and filters, page sizes and continuations apply after that exclusion. Recent ordering uses an exclusive cursor; largest and payout use offsets. Continuations are based on page fullness and may lead to an empty final page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.combos.with_raw_response.list_combo_fills()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ComboFillsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComboFillsErrorBody
```

**Async**

```python
result = await async_client.combos.with_raw_response.list_combo_fills()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ComboFillsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComboFillsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>result</code> | <code>str \| None</code> | CSV of pending, won, or lost; all clears the filter. Unknown results appear only in unfiltered lists.<br>**Default**: <code>None</code> |
| <code>legs</code> | <code>str \| None</code> | CSV of 2, 3, 4, or 5+; all clears the filter. A combo matches any named pick count.<br>**Default**: <code>None</code> |
| <code>min_stake</code> | <code>int \| None</code> | Minimum collateral in whole USDC.<br>**Default**: <code>0</code> |
| <code>min_multiplier</code> | <code>int \| None</code> | 0 disables the filter; otherwise use 2..1000000. Minimum shares per dollar at execution.<br>**Default**: <code>0</code> |
| <code>grades</code> | <code>str \| None</code> | CSV of S, A, B, C, D, F; all clears the filter. Ungraded wallets do not match.<br>**Default**: <code>None</code> |
| <code>sports</code> | <code>str \| None</code> | CSV of nfl, ncaaf, nba, wnba, baseball, hockey, soccer, tennis, table-tennis, esports, mma, boxing, golf, cricket, f1, pickleball; all clears the filter. Matches when any leg belongs to a selected sport.<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[SortOrStr](xinsider_com0/models/enums/sort.py) \| None</code> | Recent is newest first; largest ranks collateral; payout ranks buy-fill shares and excludes sells.<br>**Default**: <code>Sort.RECENT</code> |
| <code>window</code> | <code>[WindowOrStr](xinsider_com0/models/enums/window.py) \| None</code> | Defaults to all for recent and 24h for largest or payout.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Page size. Integer values outside the range are clamped to 1..200.<br>**Default**: <code>50</code> |
| <code>cursor</code> | <code>str \| None</code> | Exclusive block_number:log_index cursor for recent only; send the returned next_cursor unchanged.<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Offset for ranked largest or payout ordering; use returned next_offset.<br>**Default**: <code>0</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | ETag from a prior response; a matching representation returns 304.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ComboFillsResponse](xinsider_com0/models/combo_fills_response.py), [ListComboFillsErrorBody](xinsider_com0/errors/list_combo_fills_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ComboFillsResponse](xinsider_com0/models/combo_fills_response.py)</code> -- List combo fills

**On `Failure`**: `error` is <code>[ListComboFillsErrorBody](xinsider_com0/errors/list_combo_fills_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Content

> Source: [Content](xinsider_com0/apis/content.py)

<details>
<summary><code>def search_content(q: str, *, limit: int | None = 10, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ContentSearchResponse, SearchContentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search 0xinsider editorial content by keyword. Returns backend-owned learn, glossary, comparison, research, and trading-strategy items with canonical URLs. Opaque ranking scores are not exposed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.content.with_raw_response.search_content("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchContentErrorBody
```

**Async**

```python
result = await async_client.content.with_raw_response.search_content("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ContentSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query. Must be 1-256 characters before whitespace trimming and non-empty after trimming. |
| <code>limit</code> | <code>int \| None</code> | Maximum content items to return. Out-of-range values are clamped to 1..50.<br>**Default**: <code>10</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1ContentSearchResponse](xinsider_com0/models/api_v1_content_search_response.py), [SearchContentErrorBody](xinsider_com0/errors/search_content_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ContentSearchResponse](xinsider_com0/models/api_v1_content_search_response.py)</code> -- Editorial content search results

**On `Failure`**: `error` is <code>[SearchContentErrorBody](xinsider_com0/errors/search_content_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Events

> Source: [Events](xinsider_com0/apis/events.py)

<details>
<summary><code>def get_event_replay_since(*, cursor: str | None = None, limit: int | None = 50, trader: str | None = None, condition_id: str | None = None, min_grade: MinGradeGetEventReplaySinceOrStr | None = None, min_size: MinSize | MinSizeDict | None = None, expand: list[ExpandGetEventReplaySinceOrStr] | None = None, expand_query: list[ExpandOrStr] | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1EventsFeedSinceResponse, GetEventReplaySinceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns durable public large-trade events strictly after an opaque cursor, in commit order: events are ordered by the position at which their write became visible to every reader (whale_alerts.inserted_xid), then by whale_alerts.id, and a page never reaches past the oldest write transaction still open when it was read. A trade whose id is lower than one already delivered but whose write finished later is therefore delivered on a later request instead of being skipped (#16180). This is a separate API-key contract from the browser/session /api/events/feed stream: browser-only and private alert, following, radar, and position patch events are excluded until they have a durable public outbox. Carries large trades on sports and esports markets only (#27430).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.events.with_raw_response.get_event_replay_since()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1EventsFeedSinceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventReplaySinceErrorBody
```

**Async**

```python
result = await async_client.events.with_raw_response.get_event_replay_since()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1EventsFeedSinceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEventReplaySinceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cursor</code> | <code>str \| None</code> | Opaque event replay cursor returned as next_cursor by a prior response. The cursor maps to the global (whale_alerts.inserted_xid, whale_alerts.id) commit-order position, is valid across backend replicas, and is bound to the filter set the walk ran with (trader, condition_id, min_grade, min_size): presenting it under different filters answers 400 bad_request with error.reason cursor_expired, and the walk restarts without a cursor. Cursors issued before 2026-09-22 (id-only) stay accepted and are bound to no filters. Omit to fetch the latest durable public suffix.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum durable public whale-trade events to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>50</code> |
| <code>trader</code> | <code>str \| None</code> | Only this wallet's trades: a wallet address, trd_-prefixed trader id or username resolved against the traders table. Bound to the cursor: a cursor issued under other filters answers 400 with error.reason cursor_expired. An unknown trader matches nothing and the walk still advances.<br>**Default**: <code>None</code> |
| <code>condition_id</code> | <code>str \| None</code> | Only trades on this market: the raw provider condition_id or its mkt_-prefixed id. Bound to the cursor.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeGetEventReplaySinceOrStr](xinsider_com0/models/enums/min_grade_get_event_replay_since.py) \| None</code> | Only trades by wallets at this grade or better (S best), read from the wallet's newest ranking at request time; a wallet with no grade never passes. Bound to the cursor.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>[MinSize](xinsider_com0/models/unions/min_size.py) \| [MinSizeDict](xinsider_com0/models/unions/min_size.py) \| None</code> | Only trades of at least this USD amount. Decimal and scientific query spellings normalize exactly to cents, rounding half away from zero; maximum 1e15 USD. Pass the dataset continuation decimal string unchanged to preserve the bound. Bound to the cursor.<br>**Default**: <code>None</code> |
| <code>expand</code> | <code>list&#91;[ExpandGetEventReplaySinceOrStr](xinsider_com0/models/enums/expand_get_event_replay_since.py)&#93; \| None</code> | Backward-compatible alias for expand. Repeatable: trade.<br>**Default**: <code>None</code> |
| <code>expand_query</code> | <code>list&#91;[ExpandOrStr](xinsider_com0/models/enums/expand.py)&#93; \| None</code> | Repeatable. trade adds the public trade read to every event (the object GET /api/v1/whale-trades/{id} returns for it), from one query per page, so a page of 100 events needs no per-event detail request. Not bound to the cursor: switch it on or off mid-walk.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1EventsFeedSinceResponse](xinsider_com0/models/api_v1_events_feed_since_response.py), [GetEventReplaySinceErrorBody](xinsider_com0/errors/get_event_replay_since_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1EventsFeedSinceResponse](xinsider_com0/models/api_v1_events_feed_since_response.py)</code> -- Public event replay window

**On `Failure`**: `error` is <code>[GetEventReplaySinceErrorBody](xinsider_com0/errors/get_event_replay_since_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Games

> Source: [Games](xinsider_com0/apis/games.py)

<details>
<summary><code>def get_game(event_slug: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1GamesResponseGetGame, GetGameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The same game object GET /api/v1/games returns, for one event_slug, including soccer 1X2 home, draw and away market sides and draw_offered. The slug is the identity the live_sports_updated webhook pulse carries, so a receiver can read the full game straight from a pulse. A slug outside the published coverage returns 404, including a real Polymarket event in a sport this deployment does not serve; GET /api/v1/games names what is covered.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.games.with_raw_response.get_game("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1GamesResponseGetGame
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGameErrorBody
```

**Async**

```python
result = await async_client.games.with_raw_response.get_game("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1GamesResponseGetGame
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>event_slug</code> | <code>str</code> | The game's event slug, for example nfl-buf-nyj-2026-09-22. Matched case-insensitively. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET using a weak semantic ETag from an earlier response. A matching payload returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt but unchanged catalog still revalidates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1GamesResponseGetGame](xinsider_com0/models/api_v1_games_response_get_game.py), [GetGameErrorBody](xinsider_com0/errors/get_game_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1GamesResponseGetGame](xinsider_com0/models/api_v1_games_response_get_game.py)</code> -- One covered game

**On `Failure`**: `error` is <code>[GetGameErrorBody](xinsider_com0/errors/get_game_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_games(*, sport: str | None = None, league: str | None = None, status: Status0XinsiderComGamesApiOrStr | None = None, starts_after: RFC3339DateTime | None = None, starts_before: RFC3339DateTime | None = None, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1GamesResponse, ListGamesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One coherent game view per row: both sides with their provider ids and live scores, the UTC kickoff, the provider's own status, the esports series format, and every linked Polymarket market with its condition id and outcome token ids. Built from the same provider-first live and upcoming projections the site's sports boards use, so a request pays no provider fan-out of its own. Ordered by kickoff, then by event_slug; games whose kickoff the provider has not published sort last. coverage names the sports and leagues this deployment serves and any scope whose source was unavailable for the read, so an empty page is never ambiguous. A sport or status outside the published vocabulary returns an empty page rather than a 400. Carries the board's existing competitor-bound provider moneyline price state by default, with an observation clock and explicit incomplete or invalid state. It does not fetch another provider endpoint. Soccer 1X2 moneylines retain independent YES legs classified as home, draw and away; draw_offered is true when a classified draw leg is included. Sharp-money splits and holder identities remain on their own gated routes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.games.with_raw_response.list_games()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1GamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGamesErrorBody
```

**Async**

```python
result = await async_client.games.with_raw_response.list_games()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1GamesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGamesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>sport</code> | <code>str \| None</code> | Canonical sport bucket, case-insensitive, with - and _ read as a space: table-tennis and Table Tennis are the same bucket. Omit for every covered sport. A bucket this deployment does not serve returns an empty page.<br>**Default**: <code>None</code> |
| <code>league</code> | <code>str \| None</code> | League tag, case-insensitive, as coverage.leagues spells it: nfl, epl, cs2, euroleague. EuroLeague games use sport=Basketball and league=euroleague. Omit for every league inside the selected sports.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[Status0XinsiderComGamesApiOrStr](xinsider_com0/models/enums/status0_xinsider_com_games_api.py) \| None</code> | Keep only games in this state. A value outside the enum returns an empty page.<br>**Default**: <code>None</code> |
| <code>starts_after</code> | <code>RFC3339DateTime \| None</code> | RFC 3339 instant. Keep only games whose kickoff is at or after it. Games with no published kickoff are excluded whenever either bound is set.<br>**Default**: <code>None</code> |
| <code>starts_before</code> | <code>RFC3339DateTime \| None</code> | RFC 3339 instant. Keep only games whose kickoff is at or before it. Must be at or after starts_after.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Page size. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque gms_v1_ cursor from next_cursor. It pins the page position (kickoff and event_slug), not a snapshot: the catalog is live, so a game added or removed between pages moves with it. A cursor this endpoint did not issue returns 400 with error.param=cursor.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET using a weak semantic ETag from an earlier response. A matching payload returns 304 with an empty body; request_id, cost and as_of are excluded from the validator, so a rebuilt but unchanged catalog still revalidates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1GamesResponse](xinsider_com0/models/api_v1_games_response.py), [ListGamesErrorBody](xinsider_com0/errors/list_games_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1GamesResponse](xinsider_com0/models/api_v1_games_response.py)</code> -- A page of covered games with the deployment's published coverage

**On `Failure`**: `error` is <code>[ListGamesErrorBody](xinsider_com0/errors/list_games_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InsiderRadar

> Source: [InsiderRadar](xinsider_com0/apis/insider_radar.py)

<details>
<summary><code>def get_insider_radar_flag(id_: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1InsiderRadarResponseGetInsiderRadarFlag, GetInsiderRadarFlagErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated alias of GET /api/v1/suspicious-trades/{id} (2026-09-23), kept live until its sunset on 2027-02-01 (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the path answers 410 Gone with error.code endpoint_retired. The envelope keeps object: radar_flag, so an integration that branches on it keeps working here. Returns one suspicious-trading radar flag by raw whale_alerts.id or the rf_-prefixed id emitted by list responses. A flag on a market outside sports and esports returns 404 not_found with error.reason=market_out_of_scope (#27305); stop requesting it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insider_radar.with_raw_response.get_insider_radar_flag("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1InsiderRadarResponseGetInsiderRadarFlag
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInsiderRadarFlagErrorBody
```

**Async**

```python
result = await async_client.insider_radar.with_raw_response.get_insider_radar_flag("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1InsiderRadarResponseGetInsiderRadarFlag
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetInsiderRadarFlagErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Raw whale_alerts.id or rf_-prefixed radar flag id. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1InsiderRadarResponseGetInsiderRadarFlag](xinsider_com0/models/api_v1_insider_radar_response_get_insider_radar_flag.py), [GetInsiderRadarFlagErrorBody](xinsider_com0/errors/get_insider_radar_flag_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1InsiderRadarResponseGetInsiderRadarFlag](xinsider_com0/models/api_v1_insider_radar_response_get_insider_radar_flag.py)</code> -- Radar flag

**On `Failure`**: `error` is <code>[GetInsiderRadarFlagErrorBody](xinsider_com0/errors/get_insider_radar_flag_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_insider_radar(*, limit: int | None = 20, cursor: str | None = None, min_suspicion: float | None = 0.0, severity: SeverityOrStr | None = None, mode: ModeOrStr | None = Mode.LIVE, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1InsiderRadarResponse, ListInsiderRadarErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated alias of GET /api/v1/suspicious-trades (2026-09-23), kept live until its sunset on 2027-02-01 (#29351); responses carry Deprecation, Sunset and a Link rel="successor-version" to it, and from that date the path answers 410 Gone with error.code endpoint_retired. Stored trades whose recorded suspicion score meets the live flag threshold. Evidence contains the scorer's stored signals. Cursor-paginated by suspicion score. mode=live (default) uses fresh cached pages; mode=stable pins pagination to one published scoring generation and returns cursor_expired when scores or filters change. Sports and esports markets only (#27305): a flag on a market outside product scope is not listed, and the detail route answers it 404 not_found with error.reason=market_out_of_scope.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.insider_radar.with_raw_response.list_insider_radar()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1InsiderRadarResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsiderRadarErrorBody
```

**Async**

```python
result = await async_client.insider_radar.with_raw_response.list_insider_radar()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1InsiderRadarResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInsiderRadarErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of radar flags to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response.<br>**Default**: <code>None</code> |
| <code>min_suspicion</code> | <code>float \| None</code> | Minimum suspicion score (0-100). The live flag floor of 60 also applies.<br>**Default**: <code>0.0</code> |
| <code>severity</code> | <code>[SeverityOrStr](xinsider_com0/models/enums/severity.py) \| None</code> | Compatible filter. flag selects live threshold crossings. watch returns no rows because no live watch policy exists.<br>**Default**: <code>None</code> |
| <code>mode</code> | <code>[ModeOrStr](xinsider_com0/models/enums/mode.py) \| None</code> | Pagination mode. live (default) keeps the 120-second response cache; stable pins the walk to one published scoring generation and binds the cursor to the limit and filters.<br>**Default**: <code>Mode.LIVE</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1InsiderRadarResponse](xinsider_com0/models/api_v1_insider_radar_response.py), [ListInsiderRadarErrorBody](xinsider_com0/errors/list_insider_radar_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1InsiderRadarResponse](xinsider_com0/models/api_v1_insider_radar_response.py)</code> -- Radar flags list

**On `Failure`**: `error` is <code>[ListInsiderRadarErrorBody](xinsider_com0/errors/list_insider_radar_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LargePositions

> Source: [LargePositions](xinsider_com0/apis/large_positions.py)

<details>
<summary><code>def list_large_positions(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = None, category: str | None = None, min_grade: MinGradeOrStr | None = None, condition_id: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LargePositionsResponse, ListLargePositionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the largest current open positions from graded traders, value-descending, with opaque cursor pagination. This is a change-detection feed, not a holder list: a row needs a current value of at least 50,000 USD and a live detection in the last 24 hours, so a wallet that holds a market without moving is not listed. For every graded holder of one market use GET /api/v1/market/{condition_id}/holders. Polymarket-only by design: the large-positions scanner filters platform = 'polymarket' (backend/crates/large-positions/src/scanner.rs), so only Polymarket rows are scanned and an unknown condition_id filter returns an empty list (never fabricated rows). Sports and esports markets only (#27305): a position on a market outside product scope is not listed; a condition_id naming one returns 404 not_found with error.reason=market_out_of_scope, and a category outside sports and esports returns 400 bad_request with param=category. The teaser cap that the internal product UI applies to anonymous viewers does not apply here: the API key already proves an active Pro subscription (wire tier `insider`), so authed API callers get full access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_positions.with_raw_response.list_large_positions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargePositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargePositionsErrorBody
```

**Async**

```python
result = await async_client.large_positions.with_raw_response.list_large_positions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargePositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargePositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of large positions to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor from a previous response.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>float \| None</code> | Minimum position value in USD. Raises the feed's own floor of 50,000 USD; a smaller value does not lower it.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | One RFC 4180 CSV record of exact current provider-backed market_canonical.category values. Legacy unquoted lists such as NBA,WNBA remain valid; values containing commas, quotes, or newlines are CSV-quoted. Matching is case-insensitive. Malformed quoted input fails closed as one unknown exact category. A value outside sports and esports returns 400 bad_request with param=category (#27305), as on GET /api/v1/markets/explore.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Minimum trader grade. Matched against the trader.grade each row returns, the wallet's current grade, so every row listed shows a grade at or above this floor.<br>**Default**: <code>None</code> |
| <code>condition_id</code> | <code>str \| None</code> | Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id (round-trips a value from a list response). Must be 0x followed by 64 hexadecimal characters after any mkt_ prefix is stripped; any other value returns 400. Polymarket-only; an unknown but well-formed id returns []. A market outside sports and esports returns 404 not_found with error.reason=market_out_of_scope (#27305).<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LargePositionsResponse](xinsider_com0/models/api_v1_large_positions_response.py), [ListLargePositionsErrorBody](xinsider_com0/errors/list_large_positions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LargePositionsResponse](xinsider_com0/models/api_v1_large_positions_response.py)</code> -- Large positions list

**On `Failure`**: `error` is <code>[ListLargePositionsErrorBody](xinsider_com0/errors/list_large_positions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LargeTrades

> Source: [LargeTrades](xinsider_com0/apis/large_trades.py)

<details>
<summary><code>def get_large_trade(id_: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LargeTradesResponseGetLargeTrade, GetLargeTradeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one large trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.get_large_trade("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesResponseGetLargeTrade
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLargeTradeErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.get_large_trade("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesResponseGetLargeTrade
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLargeTradeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Raw whale_alerts.id or wt_-prefixed large trade id. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LargeTradesResponseGetLargeTrade](xinsider_com0/models/api_v1_large_trades_response_get_large_trade.py), [GetLargeTradeErrorBody](xinsider_com0/errors/get_large_trade_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LargeTradesResponseGetLargeTrade](xinsider_com0/models/api_v1_large_trades_response_get_large_trade.py)</code> -- Large trade

**On `Failure`**: `error` is <code>[GetLargeTradeErrorBody](xinsider_com0/errors/get_large_trade_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_whale_trade(id_: str, *, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WhaleTradesResponseGetWhaleTrade, GetWhaleTradeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one whale trade by raw whale_alerts.id or the wt_-prefixed id emitted by list and history responses. Deprecated alias of GET /api/v1/large-trades/{id}, kept live until its sunset on 2027-02-01 (#16304, #29351); every response carries `Deprecation: @1790132400` (RFC 9745, 2026-09-23T03:00:00Z) and a `Link` to the successor (`rel="successor-version"`) and to the versioning policy (`rel="deprecation"`). `Sunset: Mon, 01 Feb 2027 00:00:00 GMT` (RFC 8594) names that date, after which the path answers 410 Gone with error.code endpoint_retired.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.get_whale_trade("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesResponseGetWhaleTrade
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWhaleTradeErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.get_whale_trade("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesResponseGetWhaleTrade
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWhaleTradeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Raw whale_alerts.id or wt_-prefixed whale trade id. |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WhaleTradesResponseGetWhaleTrade](xinsider_com0/models/api_v1_whale_trades_response_get_whale_trade.py), [GetWhaleTradeErrorBody](xinsider_com0/errors/get_whale_trade_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WhaleTradesResponseGetWhaleTrade](xinsider_com0/models/api_v1_whale_trades_response_get_whale_trade.py)</code> -- Whale trade

**On `Failure`**: `error` is <code>[GetWhaleTradeErrorBody](xinsider_com0/errors/get_whale_trade_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_large_trade_counterparty_executions(id_: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LargeTradesCounterpartiesExecutionsResponse, ListLargeTradeCounterpartyExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a bounded execution page from the immutable snapshot emitted by large-trade detail. A stale or changed snapshot returns a cursor-expired error so clients restart from detail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_large_trade_counterparty_executions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesCounterpartiesExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradeCounterpartyExecutionsErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_large_trade_counterparty_executions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesCounterpartiesExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradeCounterpartyExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id. |
| <code>snapshot_id</code> | <code>str</code> | Counterparty snapshot ID from the large trade detail response. |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from the previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>100</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LargeTradesCounterpartiesExecutionsResponse](xinsider_com0/models/api_v1_large_trades_counterparties_executions_response.py), [ListLargeTradeCounterpartyExecutionsErrorBody](xinsider_com0/errors/list_large_trade_counterparty_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LargeTradesCounterpartiesExecutionsResponse](xinsider_com0/models/api_v1_large_trades_counterparties_executions_response.py)</code> -- Counterparty execution page

**On `Failure`**: `error` is <code>[ListLargeTradeCounterpartyExecutionsErrorBody](xinsider_com0/errors/list_large_trade_counterparty_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_large_trade_counterparty_makers(id_: str, execution_id: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse, ListLargeTradeCounterpartyMakersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution denominator across pages.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_large_trade_counterparty_makers(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesCounterpartiesExecutionsMakersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradeCounterpartyMakersErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_large_trade_counterparty_makers(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesCounterpartiesExecutionsMakersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradeCounterpartyMakersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Large trade ID. Accepts wt_-prefixed or raw whale_alerts.id. |
| <code>execution_id</code> | <code>str</code> | Counterparty execution ID from the parent response. |
| <code>snapshot_id</code> | <code>str</code> | Counterparty snapshot ID from the large trade detail response. |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from the previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse](xinsider_com0/models/api_v1_large_trades_counterparties_executions_makers_response.py), [ListLargeTradeCounterpartyMakersErrorBody](xinsider_com0/errors/list_large_trade_counterparty_makers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse](xinsider_com0/models/api_v1_large_trades_counterparties_executions_makers_response.py)</code> -- Counterparty maker page

**On `Failure`**: `error` is <code>[ListLargeTradeCounterpartyMakersErrorBody](xinsider_com0/errors/list_large_trade_counterparty_makers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_large_trade_history(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, condition_id: str | None = None, trader: str | None = None, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, platform: PlatformOrStr | None = None, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LargeTradesHistoryResponse, ListLargeTradeHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns historical large trades from local whale_alerts rows, not request-time provider fetches. Filter by condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored trade on any other market is left out before LIMIT. POINT IN TIME: signal_score, trader.grade and the min_grade filter carry today's values on every row however old, so a backtest that selects by them selects wallets on what they did after the trade. The point-in-time fields are recorded_signal_score (from 2026-08-03T11:59Z; null before, and never backfilled, because the trader statistics it reads at insert were not kept for older rows) and trader.grade_at_trade with trader.grade_at_trade_status (from 2026-09-19T23:00Z; unknown before). CAPTURE RULES changed over the archive's life: rows before 2026-02-02 are sparse (at most a few hundred a month); from 2026-02-02 the floor was 3,000 USD (1.4% of rows through 2026-07-05 are smaller) and trades at any price were kept; from 2026-07-06 a trade is kept at 10,000 USD or more (1,000 USD in earnings markets) and only when priced below 0.97 (0.99 in earnings markets). Pass min_size=10000 for one size rule across the whole range; monthly row counts still follow the sports calendar. Until 2026-07-17 one match could be stored twice, once per wallet: from 2026-05-01 to 2026-07-17, 27.7% of rows at 10,000 USD or more share a transaction and market with another stored wallet, almost always a Yes buyer and a No buyer filled against each other. From 2026-07-18 a row is the taker's side only. Before 2026-05 the transaction hash is mostly absent, so the share cannot be measured there. From 2026-09-23 a fill must ALSO be at least 0.1% of its market's recorded traded volume, Polymarket's own share count, so a $10,000 print that lands in a market which has already traded tens of millions of shares is no longer kept; rows written before that date were not re-filtered. The response adds a top-level `data_quality` object beside `data`, grouping alert, trade, trader, ranking, market, and volume fields by their database writer. `whale_alerts.inserted_xid` is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the ETag; `meta` continues to hold transport cache facts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_large_trade_history()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradeHistoryErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_large_trade_history()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradeHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a query parameter.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>float \| None</code> | Minimum trade size in USD. The capture floor was 3,000 USD before 2026-07-06 and 10,000 USD from then (1,000 USD in earnings markets), so 10000 gives one size rule across the whole archive. From 2026-09-23 a fill must also be at least 0.1% of its market's recorded traded volume (Polymarket's own share count); rows written before that date were not re-filtered.<br>**Default**: <code>5000.0</code> |
| <code>condition_id</code> | <code>str \| None</code> | Exact raw provider condition_id. Unknown markets return an empty list.<br>**Default**: <code>None</code> |
| <code>trader</code> | <code>str \| None</code> | Trader wallet address, timestamp-suffixed wallet alias, username, or trd_-prefixed trader ID, resolved against the traders table. Unknown traders return an empty list.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Minimum trader grade as of today (trader.grade), not at trade time. On a historical window it selects wallets by a grade they may have earned after the trade; for a point-in-time rule filter on trader.grade_at_trade instead. A means S or A, B means S, A or B.<br>**Default**: <code>None</code> |
| <code>suspicious_only</code> | <code>bool \| None</code> | When true, return only rows with persisted suspicion_score >= 60. The filter is applied before SQL-backed limit + 1 pagination.<br>**Default**: <code>False</code> |
| <code>platform</code> | <code>[PlatformOrStr](xinsider_com0/models/enums/platform.py) \| None</code> | Filter by whale_alerts.platform. all is equivalent to omitted.<br>**Default**: <code>None</code> |
| <code>from_</code> | <code>RFC3339DateTime \| None</code> | Inclusive RFC3339 lower bound on whale_alerts.traded_at.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>RFC3339DateTime \| None</code> | Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.<br>**Default**: <code>None</code> |
| <code>min_market_volume_share</code> | <code>float \| None</code> | Keep only trades whose market_volume_share is known and at least this. A fraction, not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[Sort0XinsiderComLargeTradesApiOrStr](xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py) \| None</code> | Order of the returned page. recent is newest first and is the default. market_volume_share ranks by each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor is bound to the order it was minted in, so a continuation cannot cross from one order into the other.<br>**Default**: <code>Sort0XinsiderComLargeTradesApi.RECENT</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LargeTradesHistoryResponse](xinsider_com0/models/api_v1_large_trades_history_response.py), [ListLargeTradeHistoryErrorBody](xinsider_com0/errors/list_large_trade_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LargeTradesHistoryResponse](xinsider_com0/models/api_v1_large_trades_history_response.py)</code> -- Historical large trade replay

**On `Failure`**: `error` is <code>[ListLargeTradeHistoryErrorBody](xinsider_com0/errors/list_large_trade_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_large_trades(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, since: str | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LargeTradesResponse, ListLargeTradesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category, trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not returned by since. The response adds a top-level `data_quality` object beside `data`, grouping alert, trade, trader, ranking, market, and volume fields by their database writer. `whale_alerts.inserted_xid` is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the ETag; `meta` continues to hold transport cache facts. Pass since to poll for new trades: the answer holds only the trades recorded after the one you name, and with If-None-Match a poll that finds none is 304 with an empty body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_large_trades()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradesErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_large_trades()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LargeTradesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLargeTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>float \| None</code> | Minimum trade size in USD.<br>**Default**: <code>5000.0</code> |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Minimum trader grade.<br>**Default**: <code>None</code> |
| <code>suspicious_only</code> | <code>bool \| None</code> | When true, return only rows with persisted suspicion_score >= 60. The filter is applied before SQL-backed limit + 1 pagination.<br>**Default**: <code>False</code> |
| <code>min_market_volume_share</code> | <code>float \| None</code> | Keep only trades whose market_volume_share is known and at least this. A fraction, not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[Sort0XinsiderComLargeTradesApiOrStr](xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py) \| None</code> | Order of the returned page. recent is newest first and is the default. market_volume_share ranks by each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable last. That ranking reads the last 30 days, because the share is computed for each request and an unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order it was minted in, so a continuation cannot cross from one order into the other.<br>**Default**: <code>Sort0XinsiderComLargeTradesApi.RECENT</code> |
| <code>since</code> | <code>str \| None</code> | Return only the trades recorded after this one. Pass the id of a large trade this API returned (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor pages within it. After means commit order: a trade recorded late with an earlier traded_at is still returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To poll, send the id of the first trade on the first page of your last answer that had trades, with If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since; request the list without since and continue from its first trade.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LargeTradesResponse](xinsider_com0/models/api_v1_large_trades_response.py), [ListLargeTradesErrorBody](xinsider_com0/errors/list_large_trades_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LargeTradesResponse](xinsider_com0/models/api_v1_large_trades_response.py)</code> -- List of large trades

**On `Failure`**: `error` is <code>[ListLargeTradesErrorBody](xinsider_com0/errors/list_large_trades_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_whale_trade_counterparty_executions(id_: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsResponse, ListWhaleTradeCounterpartyExecutionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a bounded execution page from the immutable snapshot emitted by whale-trade detail. A stale or changed snapshot returns a cursor-expired error so clients restart from detail. Deprecated alias of GET /api/v1/large-trades/{id}/counterparties/executions, kept live until its sunset on 2027-02-01 (#16304, #29351); every response carries `Deprecation: @1790132400` (RFC 9745, 2026-09-23T03:00:00Z) and a `Link` to the successor (`rel="successor-version"`) and to the versioning policy (`rel="deprecation"`). `Sunset: Mon, 01 Feb 2027 00:00:00 GMT` (RFC 8594) names that date, after which the path answers 410 Gone with error.code endpoint_retired.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_whale_trade_counterparty_executions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesCounterpartiesExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradeCounterpartyExecutionsErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_whale_trade_counterparty_executions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesCounterpartiesExecutionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradeCounterpartyExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id. |
| <code>snapshot_id</code> | <code>str</code> | Counterparty snapshot ID from the whale trade detail response. |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from the previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of counterparty execution rows to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>100</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WhaleTradesCounterpartiesExecutionsResponse](xinsider_com0/models/api_v1_whale_trades_counterparties_executions_response.py), [ListWhaleTradeCounterpartyExecutionsErrorBody](xinsider_com0/errors/list_whale_trade_counterparty_executions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WhaleTradesCounterpartiesExecutionsResponse](xinsider_com0/models/api_v1_whale_trades_counterparties_executions_response.py)</code> -- Counterparty execution page

**On `Failure`**: `error` is <code>[ListWhaleTradeCounterpartyExecutionsErrorBody](xinsider_com0/errors/list_whale_trade_counterparty_executions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_whale_trade_counterparty_makers(id_: str, execution_id: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse, ListWhaleTradeCounterpartyMakersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a bounded maker-wallet page for one exact execution. Percentages keep the complete execution denominator across pages. Deprecated alias of GET /api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers, kept live until its sunset on 2027-02-01 (#16304, #29351); every response carries `Deprecation: @1790132400` (RFC 9745, 2026-09-23T03:00:00Z) and a `Link` to the successor (`rel="successor-version"`) and to the versioning policy (`rel="deprecation"`). `Sunset: Mon, 01 Feb 2027 00:00:00 GMT` (RFC 8594) names that date, after which the path answers 410 Gone with error.code endpoint_retired.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_whale_trade_counterparty_makers(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradeCounterpartyMakersErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_whale_trade_counterparty_makers(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradeCounterpartyMakersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Whale trade ID. Accepts wt_-prefixed or raw whale_alerts.id. |
| <code>execution_id</code> | <code>str</code> | Counterparty execution ID from the parent response. |
| <code>snapshot_id</code> | <code>str</code> | Counterparty snapshot ID from the whale trade detail response. |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from the previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of maker rows to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse](xinsider_com0/models/api_v1_whale_trades_counterparties_executions_makers_response.py), [ListWhaleTradeCounterpartyMakersErrorBody](xinsider_com0/errors/list_whale_trade_counterparty_makers_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse](xinsider_com0/models/api_v1_whale_trades_counterparties_executions_makers_response.py)</code> -- Counterparty maker page

**On `Failure`**: `error` is <code>[ListWhaleTradeCounterpartyMakersErrorBody](xinsider_com0/errors/list_whale_trade_counterparty_makers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_whale_trade_history(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, condition_id: str | None = None, trader: str | None = None, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, platform: PlatformOrStr | None = None, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WhaleTradesHistoryResponse, ListWhaleTradeHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns historical whale trades from local whale_alerts rows, not request-time provider fetches. Filter by condition_id, trader, category, minimum grade, persisted suspicion, platform, and RFC3339 from/to windows. All filters are pushed into SQL before LIMIT, every request uses SQL-backed limit + 1 pagination, and results are ordered newest first by traded_at desc, id desc. Metadata exposes local_replay source and best_effort completeness. Returns trades on sports and esports markets only (#27430), across the whole archive: a stored trade on any other market is left out before LIMIT. Deprecated alias of GET /api/v1/large-trades/history, kept live until its sunset on 2027-02-01 (#16304, #29351); every response carries `Deprecation: @1790132400` (RFC 9745, 2026-09-23T03:00:00Z) and a `Link` to the successor (`rel="successor-version"`) and to the versioning policy (`rel="deprecation"`). `Sunset: Mon, 01 Feb 2027 00:00:00 GMT` (RFC 8594) names that date, after which the path answers 410 Gone with error.code endpoint_retired. The response adds a top-level `data_quality` object beside `data`, grouping alert, trade, trader, ranking, market, and volume fields by their database writer. `whale_alerts.inserted_xid` is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the ETag; `meta` continues to hold transport cache facts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_whale_trade_history()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradeHistoryErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_whale_trade_history()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesHistoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradeHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of historical large trades to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor. Prefix: wth_. URL-encode when replaying as a query parameter.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>float \| None</code> | Minimum trade size in USD.<br>**Default**: <code>5000.0</code> |
| <code>condition_id</code> | <code>str \| None</code> | Exact raw provider condition_id. Unknown markets return an empty list.<br>**Default**: <code>None</code> |
| <code>trader</code> | <code>str \| None</code> | Trader wallet address, timestamp-suffixed wallet alias, or username resolved against the traders table. Unknown traders return an empty list.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Minimum trader grade.<br>**Default**: <code>None</code> |
| <code>suspicious_only</code> | <code>bool \| None</code> | When true, return only rows with persisted suspicion_score >= 60. The filter is applied before SQL-backed limit + 1 pagination.<br>**Default**: <code>False</code> |
| <code>platform</code> | <code>[PlatformOrStr](xinsider_com0/models/enums/platform.py) \| None</code> | Filter by whale_alerts.platform. all is equivalent to omitted.<br>**Default**: <code>None</code> |
| <code>from_</code> | <code>RFC3339DateTime \| None</code> | Inclusive RFC3339 lower bound on whale_alerts.traded_at.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>RFC3339DateTime \| None</code> | Exclusive RFC3339 upper bound on whale_alerts.traded_at. Must be after from when both are present.<br>**Default**: <code>None</code> |
| <code>min_market_volume_share</code> | <code>float \| None</code> | Keep only trades whose market_volume_share is known and at least this. A fraction, not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[Sort0XinsiderComLargeTradesApiOrStr](xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py) \| None</code> | Order of the returned page. recent is newest first and is the default. market_volume_share ranks by each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable last. That ranking reads from, or the last 30 days when from is omitted, for the same reason. A cursor is bound to the order it was minted in, so a continuation cannot cross from one order into the other.<br>**Default**: <code>Sort0XinsiderComLargeTradesApi.RECENT</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WhaleTradesHistoryResponse](xinsider_com0/models/api_v1_whale_trades_history_response.py), [ListWhaleTradeHistoryErrorBody](xinsider_com0/errors/list_whale_trade_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WhaleTradesHistoryResponse](xinsider_com0/models/api_v1_whale_trades_history_response.py)</code> -- Historical whale trade replay

**On `Failure`**: `error` is <code>[ListWhaleTradeHistoryErrorBody](xinsider_com0/errors/list_whale_trade_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_whale_trades(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, since: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WhaleTradesResponse, ListWhaleTradesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns recent large trades with signal scoring and persisted suspicion facts. Filter by size, category, trader grade, or persisted suspicion. Filters are applied before pagination, and every request uses SQL-backed limit + 1 pagination so has_more and next_cursor reflect the filtered result set. Cursor-paginated, newest first. Market categories come from provider-backed market_canonical identity. Returns trades on sports and esports markets only (#27430): a trade on any other market is not listed, not counted toward has_more, and not returned by since. Deprecated alias of GET /api/v1/large-trades, kept live until its sunset on 2027-02-01 (#16304, #29351); every response carries `Deprecation: @1790132400` (RFC 9745, 2026-09-23T03:00:00Z) and a `Link` to the successor (`rel="successor-version"`) and to the versioning policy (`rel="deprecation"`). `Sunset: Mon, 01 Feb 2027 00:00:00 GMT` (RFC 8594) names that date, after which the path answers 410 Gone with error.code endpoint_retired. The response adds a top-level `data_quality` object beside `data`, grouping alert, trade, trader, ranking, market, and volume fields by their database writer. `whale_alerts.inserted_xid` is reported as unknown because it is a transaction identifier rather than a timestamp. Its stored clocks are part of the ETag; `meta` continues to hold transport cache facts. Pass since to poll for new trades: the answer holds only the trades recorded after the one you name, and with If-None-Match a poll that finds none is 304 with an empty body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.large_trades.with_raw_response.list_whale_trades()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradesErrorBody
```

**Async**

```python
result = await async_client.large_trades.with_raw_response.list_whale_trades()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WhaleTradesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWhaleTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of recent large trades to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>float \| None</code> | Minimum trade size in USD.<br>**Default**: <code>5000.0</code> |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Sports and esports only (#27430): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Minimum trader grade as of today (trader.grade). A means S or A, B means S, A or B.<br>**Default**: <code>None</code> |
| <code>suspicious_only</code> | <code>bool \| None</code> | When true, return only rows with persisted suspicion_score >= 60. The filter is applied before SQL-backed limit + 1 pagination.<br>**Default**: <code>False</code> |
| <code>min_market_volume_share</code> | <code>float \| None</code> | Keep only trades whose market_volume_share is known and at least this. A fraction, not a percent: 0.01 is one percent of the market's traded volume. A trade whose share is unavailable is never returned by a non-zero value, because an unavailable share cannot be said to clear a floor.<br>**Default**: <code>None</code> |
| <code>sort</code> | <code>[Sort0XinsiderComLargeTradesApiOrStr](xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py) \| None</code> | Order of the returned page. recent is newest first and is the default. market_volume_share ranks by each trade's share of its market's traded volume, biggest first, with a trade whose share is unavailable last. That ranking reads the last 30 days, because the share is computed for each request and an unbounded ranking cannot be served inside the documented latency budget. A cursor is bound to the order it was minted in, so a continuation cannot cross from one order into the other.<br>**Default**: <code>Sort0XinsiderComLargeTradesApi.RECENT</code> |
| <code>since</code> | <code>str \| None</code> | Return only the trades recorded after this one. Pass the id of a large trade this API returned (wt_<n>, or the bare integer). The answer keeps the list shape and newest-first order, and next_cursor pages within it. After means commit order: a trade recorded late with an earlier traded_at is still returned, and a trade whose write has not committed yet is returned on a later poll, never skipped. To poll, send the id of the first trade on the first page of your last answer that had trades, with If-None-Match set to the ETag you last received; when nothing new was recorded the answer is 304 with an empty body. A late trade can come back once, so deduplicate on id. Only with sort=recent. An id that names no trade, or one more than 10000 trades behind the newest, answers 400 with error.param since; request the list without since and continue from its first trade.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WhaleTradesResponse](xinsider_com0/models/api_v1_whale_trades_response.py), [ListWhaleTradesErrorBody](xinsider_com0/errors/list_whale_trades_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WhaleTradesResponse](xinsider_com0/models/api_v1_whale_trades_response.py)</code> -- List of whale trades

**On `Failure`**: `error` is <code>[ListWhaleTradesErrorBody](xinsider_com0/errors/list_whale_trades_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Leaderboard

> Source: [Leaderboard](xinsider_com0/apis/leaderboard.py)

<details>
<summary><code>def list_leaderboard(*, limit: int | None = 20, cursor: str | None = None, category: str | None = None, strategy: StrategyOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LeaderboardResponse, ListLeaderboardErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns ranked traders (grades S/A/B) sorted by score descending. Supports cursor pagination and optional category/strategy filters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.leaderboard.with_raw_response.list_leaderboard()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LeaderboardResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLeaderboardErrorBody
```

**Async**

```python
result = await async_client.leaderboard.with_raw_response.list_leaderboard()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LeaderboardResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLeaderboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of ranked traders to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque lbv1_ pagination cursor from a prior response. It binds the finite score/address boundary to the committed leaderboard generation and the effective category/strategy filters; legacy, malformed, non-finite, and unsupported-version cursors are rejected.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | Filter by category: a sport or esports bucket. Values are matched to canonical category buckets: league values fold into their sport (NBA and NCAAB into Basketball, NFL into Football). Mapped buckets are case-insensitive; passthrough buckets (Cricket, Sports) match case-sensitively against the provider-native bucket key, so use exact casing. Sports and esports only (#27306): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>strategy</code> | <code>[StrategyOrStr](xinsider_com0/models/enums/strategy.py) \| None</code> | Filter by observed trading style. Current styles: two_sided, category_focused, high_activity, diversified, mixed, unclassified. Current styles count the wallet's sports and esports markets only. The ten archetype keys retired on 2026-10-01 (accumulator, algo_trader, arbitrageur, directional, event_driven, market_maker, momentum, scalper, speculator, swing_trader) are still accepted and match no wallet. Style describes recorded behavior; grade measures performance.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LeaderboardResponse](xinsider_com0/models/api_v1_leaderboard_response.py), [ListLeaderboardErrorBody](xinsider_com0/errors/list_leaderboard_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LeaderboardResponse](xinsider_com0/models/api_v1_leaderboard_response.py)</code> -- Ranked trader list

**On `Failure`**: `error` is <code>[ListLeaderboardErrorBody](xinsider_com0/errors/list_leaderboard_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trending_wallets(*, limit: int | None = 20, cursor: str | None = None, window: Window0XinsiderComLeaderboardApiOrStr | None = Window0XinsiderComLeaderboardApi._7D, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1LeaderboardTrendingResponse, ListTrendingWalletsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns wallets ranked by Polymarket weekly/monthly P&L (Polymarket-only discovery), with opaque page-cursor pagination. trending_pnl_usd and the by-PNL row order come from Polymarket's canonical leaderboard (data-api.polymarket.com/v2/leaderboard?time_period=week|month&sort_by=PNL), not a locally summed realized-leaf total. Each row also carries window volume, distinct markets, grade, hot-streak tier, and daily_pnl_series: the wallet's sports and esports realized P&L on each UTC day of the window, with daily_pnl_series_status ready or pending (pending: the series is empty and never means zero). It leaves out non-sports markets, so it does not sum to trending_pnl_usd. The response comes from a retained Redis board: meta.cached is true, and meta.cache_age_s reports the original board age when known (omitted when unknown). A backend read of a board at least 120 seconds old attempts a detached refresh; after a quiet spell a product board may be up to a day old. HTTP freshness ends at 120 seconds; max-age plus stale-while-revalidate cannot exceed the remaining original retention. Unknown age grants no cache window. A true cold read returns 503 (warming, retry-after), never a fabricated ranking. Polymarket-only: the read model filters platform = 'polymarket'. Cursors are bound to the effective limit, window and ranked-board generation; a changed board or request scope returns 400 with error.reason=cursor_expired, and legacy page-only cursors must restart from page one.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.leaderboard.with_raw_response.list_trending_wallets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LeaderboardTrendingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrendingWalletsErrorBody
```

**Async**

```python
result = await async_client.leaderboard.with_raw_response.list_trending_wallets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1LeaderboardTrendingResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTrendingWalletsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Polymarket's weekly leaderboard caps the ranked set at 50 wallets; requests above 50 still return at most 50. Out-of-range values are clamped to 1..50.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor from a previous response, bound to its effective limit, window and ranked-board generation. A changed board or request scope returns error.reason=cursor_expired; legacy page-only cursors must restart from page one.<br>**Default**: <code>None</code> |
| <code>window</code> | <code>[Window0XinsiderComLeaderboardApiOrStr](xinsider_com0/models/enums/window0_xinsider_com_leaderboard_api.py) \| None</code> | Trailing window.<br>**Default**: <code>Window0XinsiderComLeaderboardApi._7D</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1LeaderboardTrendingResponse](xinsider_com0/models/api_v1_leaderboard_trending_response.py), [ListTrendingWalletsErrorBody](xinsider_com0/errors/list_trending_wallets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1LeaderboardTrendingResponse](xinsider_com0/models/api_v1_leaderboard_trending_response.py)</code> -- Trending wallets list

**On `Failure`**: `error` is <code>[ListTrendingWalletsErrorBody](xinsider_com0/errors/list_trending_wallets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Mcp

> Source: [Mcp](xinsider_com0/apis/mcp.py)

<details>
<summary><code>def create_mcp_json_rpc_response(body: ApiV1McpRequest | ApiV1McpRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, mcp_session_id: str | None = None, mcp_protocol_version: McpProtocolVersionOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1McpResponse, CreateMcpJsonRpcResponseErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Model Context Protocol (MCP) Streamable HTTP transport. Accepts one JSON-RPC 2.0 request or notification. ID-bearing initialize, ping, tools/list, and tools/call requests receive one same-ID JSON-RPC response. ID-less ping, notifications/initialized, and notifications/cancelled receive HTTP 202 with no body; other ID-less methods and unsolicited response messages receive HTTP 400 with no body. Unknown cancellation IDs are ignored; cancellation does not stop running tool work. Only tools/call is counted against the per-minute request budget, the monthly quota and pay-as-you-go usage; every other message, with or without a key, spends none of them and reports the per-IP budget in RateLimit-* (since 2026-10-18). Remote MCP exposes 55 read-only tools for public V1 read operations: get_leaderboard, get_trader, batch_get_traders, get_large_trades, get_large_trade, get_large_trades_history, get_whale_trades, get_whale_trade, get_whale_trades_history, get_edge_hunter, list_games, get_game, get_market_flow, batch_get_market_flow, get_market_intel, batch_get_market_intel, get_sharp_money_flows, get_smart_money_flows, get_market_snapshot, get_suspicious_trades, get_suspicious_trade, get_insider_radar, get_insider_radar_flag, get_positions, get_position_timeline, get_position_timeline_by_id, search_markets, search_content, explore_markets, get_event_replay_since, list_webhooks, get_webhook, get_daily_report_snapshot, get_weekly_report_snapshot, get_monthly_report_snapshot, get_report, get_trader_export_snapshot, get_coverage, get_platforms, get_large_positions, get_trending_wallets, get_trader_pnl, get_pick_of_the_day, get_pick_of_the_day_ledger_entry, get_pick_of_the_day_archive, get_trader_context, get_trader_categories, get_trader_grade_at, get_market_holders, get_market_candles, get_combo_fills, get_combos_summary, get_combo, get_large_trade_counterparty_executions, get_large_trade_counterparty_makers. Webhook create/update/delete/verify/rotate operations are intentionally not exposed as remote MCP tools. The remote endpoint advertises tools only; it does not implement resources/list, resources/read, prompts/list, or prompts/get. Each tool dispatches to the matching /api/v1/* handler in-process so auth, rate limits, and payload shape match. initialize, notifications/initialized, ping and tools/list answer without a credential; tools/call (and any GET) need Authorization: Bearer with an OAuth 2.1 access token (see the oauth2 security scheme; a tool outside the token's scopes returns isError) or an API key, and without one answer HTTP 401 with a WWW-Authenticate challenge whose resource_metadata names the RFC 9728 document at /.well-known/oauth-protected-resource/api/v1/mcp. A key in a ?token= query parameter is rejected on every authenticated route (the public routes ignore it) with 401 invalid_api_key and error.reason api_key_in_query, because URLs land in shell history, browser history, and logs; a client that can only take a URL can run the @0xinsider/mcp stdio package. Mcp-Session-Id is minted on initialize and echoed on every response. Origin header, when present, is validated against the 0xinsider + localhost allowlist. tools/call arguments are validated against the tool's advertised inputSchema before anything runs: a non-object, an unknown key, a wrong type, an out-of-range number, a value outside an enum or an argument combination outside a oneOf answers a tool result with isError true whose text names the field, never a query built from the arguments that fit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mcp.with_raw_response.create_mcp_json_rpc_response(ApiV1McpRequest(method=Method.INITIALIZE))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1McpResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMcpJsonRpcResponseErrorBody
```

**Async**

```python
result = await async_client.mcp.with_raw_response.create_mcp_json_rpc_response(
    ApiV1McpRequest(method=Method.INITIALIZE)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1McpResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateMcpJsonRpcResponseErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1McpRequest](xinsider_com0/models/api_v1_mcp_request.py) \| [ApiV1McpRequestDict](xinsider_com0/models/api_v1_mcp_request.py)</code> | MCP JSON-RPC 2.0 request or notification envelope. Omit id for supported notifications. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>mcp_session_id</code> | <code>str \| None</code> | Session ID minted by the server on initialize; echoed on every subsequent request.<br>**Default**: <code>None</code> |
| <code>mcp_protocol_version</code> | <code>[McpProtocolVersionOrStr](xinsider_com0/models/enums/mcp_protocol_version.py) \| None</code> | The negotiated MCP protocol revision, sent on every request after initialize (MCP Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1McpResponse](xinsider_com0/models/api_v1_mcp_response.py), [CreateMcpJsonRpcResponseErrorBody](xinsider_com0/errors/create_mcp_json_rpc_response_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1McpResponse](xinsider_com0/models/api_v1_mcp_response.py)</code> -- JSON-RPC response

**On `Failure`**: `error` is <code>[CreateMcpJsonRpcResponseErrorBody](xinsider_com0/errors/create_mcp_json_rpc_response_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[McpJsonRpcError](xinsider_com0/models/mcp_json_rpc_error.py)</code> |
| 401, 402, 403, 429, 500 | <code>[ApiError0XinsiderComMcpApi](xinsider_com0/models/api_error0_xinsider_com_mcp_api.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def open_mcp_event_stream(*, x_query_validation: XQueryValidationOrStr | None = None, mcp_session_id: str | None = None, mcp_protocol_version: McpProtocolVersionOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, OpenMcpEventStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The MCP Streamable HTTP transport lets a client GET the endpoint to open a server-to-client text/event-stream, and lets the server answer 405 Method Not Allowed when it offers no such stream. This server sends no notifications, so an authenticated GET answers 405 with Allow: POST, a JSON-RPC error body (code -32004) and X-Mcp-Error-Code: -32004; a conforming client (the reference @modelcontextprotocol/sdk included) reads the 405 as no stream here and does not retry. Without a credential the GET answers 401 with the WWW-Authenticate challenge naming /.well-known/oauth-protected-resource/api/v1/mcp, which is where a client that has only run the public handshake learns to start the OAuth flow. Until 2026-09-22 an authenticated GET answered 200 text/event-stream and closed the body at once, which conforming clients reconnected to every second. Every JSON-RPC request goes over POST. Since 2026-10-18 the authenticated 405 spends no per-minute request, monthly quota or pay-as-you-go usage, and reports the per-IP budget in RateLimit-*.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.mcp.with_raw_response.open_mcp_event_stream()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OpenMcpEventStreamErrorBody
```

**Async**

```python
result = await async_client.mcp.with_raw_response.open_mcp_event_stream()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type OpenMcpEventStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>mcp_session_id</code> | <code>str \| None</code> | Session ID minted by the server on initialize.<br>**Default**: <code>None</code> |
| <code>mcp_protocol_version</code> | <code>[McpProtocolVersionOrStr](xinsider_com0/models/enums/mcp_protocol_version.py) \| None</code> | The negotiated MCP protocol revision, sent on every request after initialize (MCP Streamable HTTP transport). Accepted values: 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05. Any other value answers HTTP 400 with JSON-RPC error -32600. Absent, the request is served as 2025-03-26.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [OpenMcpEventStreamErrorBody](xinsider_com0/errors/open_mcp_event_stream_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[OpenMcpEventStreamErrorBody](xinsider_com0/errors/open_mcp_event_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 429, 500 | <code>[ApiError0XinsiderComMcpApi](xinsider_com0/models/api_error0_xinsider_com_mcp_api.py)</code> |
| 405 | <code>[McpJsonRpcError](xinsider_com0/models/mcp_json_rpc_error.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Markets

> Source: [Markets](xinsider_com0/apis/markets.py)

<details>
<summary><code>def batch_get_market_flow(body: ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketsFlowBatchResponse, BatchGetMarketFlowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns each market's flow and top positions for 1-25 raw provider condition_id values. Results preserve request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search or explore.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.batch_get_market_flow(
    ApiV1MarketsFlowBatchRequest(condition_ids=["0x1234567890abcdef"], timeframe=TimeframeVariantByfwzh._24H)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsFlowBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMarketFlowErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.batch_get_market_flow(
    ApiV1MarketsFlowBatchRequest(condition_ids=["0x1234567890abcdef"], timeframe=TimeframeVariantByfwzh._24H)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsFlowBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMarketFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1MarketsFlowBatchRequest](xinsider_com0/models/api_v1_markets_flow_batch_request.py) \| [ApiV1MarketsFlowBatchRequestDict](xinsider_com0/models/api_v1_markets_flow_batch_request.py)</code> | Batch market-flow request. Supply 1-25 condition IDs and an optional shared timeframe. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketsFlowBatchResponse](xinsider_com0/models/api_v1_markets_flow_batch_response.py), [BatchGetMarketFlowErrorBody](xinsider_com0/errors/batch_get_market_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketsFlowBatchResponse](xinsider_com0/models/api_v1_markets_flow_batch_response.py)</code> -- Ordered batch market-flow results

**On `Failure`**: `error` is <code>[BatchGetMarketFlowErrorBody](xinsider_com0/errors/batch_get_market_flow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 413, 415, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_market_intel(body: ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketsIntelBatchResponse, BatchGetMarketIntelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated since #16312: use POST /api/v1/markets/flow/batch, which returns the same items under object market_flow_batch. This path stays live until its sunset on 2027-02-01 (#29351), keeps object market_intel_batch, and answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code endpoint_retired. Returns each market's flow and top positions for 1-25 raw provider condition_id values. Results preserve request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before execution. Do not pass prefixed mkt_ IDs; use market.condition_id from search or explore.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.batch_get_market_intel(
    ApiV1MarketsIntelBatchRequest(condition_ids=["0x1234567890abcdef"], timeframe=TimeframeVariantByfwzh._24H)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsIntelBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMarketIntelErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.batch_get_market_intel(
    ApiV1MarketsIntelBatchRequest(condition_ids=["0x1234567890abcdef"], timeframe=TimeframeVariantByfwzh._24H)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsIntelBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetMarketIntelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1MarketsIntelBatchRequest](xinsider_com0/models/api_v1_markets_intel_batch_request.py) \| [ApiV1MarketsIntelBatchRequestDict](xinsider_com0/models/api_v1_markets_intel_batch_request.py)</code> | Batch market-intelligence request. Supply 1-25 condition IDs and an optional shared timeframe. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketsIntelBatchResponse](xinsider_com0/models/api_v1_markets_intel_batch_response.py), [BatchGetMarketIntelErrorBody](xinsider_com0/errors/batch_get_market_intel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketsIntelBatchResponse](xinsider_com0/models/api_v1_markets_intel_batch_response.py)</code> -- Ordered batch market intelligence results

**On `Failure`**: `error` is <code>[BatchGetMarketIntelErrorBody](xinsider_com0/errors/batch_get_market_intel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 413, 415, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def explore_markets(*, category: str | None = None, status: StatusActiveAllOrStr | None = StatusActiveAll.ALL, platform: Platform0XinsiderComMarketsApiOrStr | None = Platform0XinsiderComMarketsApi.POLYMARKET, sort: Sort0XinsiderComMarketsApiOrStr | None = Sort0XinsiderComMarketsApi.TRENDING, cursor: str | None = None, limit: int | None = 24, q: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketsExploreResponse, ExploreMarketsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Browse whale-active titled markets with category, platform, status, and keyword filters. Explore is Polymarket-only: the platform parameter is accepted for backward-compatibility but every request returns Polymarket markets. Paginates visible discovery entries rather than raw market rows, returns live category/platform facets alongside grouped event clusters or standalone markets, and includes total on the first page only. Each grouped event contains at most 12 markets, retaining the selected representative within that cap. Categories come straight from provider metadata (Polymarket Gamma) and facets are flat value/label/count rows. Returns sports and esports markets only (#27411).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.explore_markets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsExploreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExploreMarketsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.explore_markets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsExploreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExploreMarketsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Facet values are returned as the canonical bucket. Sports and esports only (#27411): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusActiveAllOrStr](xinsider_com0/models/enums/status_active_all.py) \| None</code> | Filter by market status. A market is closed once Polymarket has closed trading or it has resolved, and active otherwise; all returns both.<br>**Default**: <code>StatusActiveAll.ALL</code> |
| <code>platform</code> | <code>[Platform0XinsiderComMarketsApiOrStr](xinsider_com0/models/enums/platform0_xinsider_com_markets_api.py) \| None</code> | Filter by source platform. Explore is Polymarket-only; polymarket is the only supported value and the parameter is accepted for backward-compatibility but does not change the result set.<br>**Default**: <code>Platform0XinsiderComMarketsApi.POLYMARKET</code> |
| <code>sort</code> | <code>[Sort0XinsiderComMarketsApiOrStr](xinsider_com0/models/enums/sort0_xinsider_com_markets_api.py) \| None</code> | Sort order for the discovery feed. `large_trades` ranks by large-trade activity; `whales` is its deprecated spelling and selects the same order until its sunset on 2027-02-01 (#29352); from then it answers 400 bad_request.<br>**Default**: <code>Sort0XinsiderComMarketsApi.TRENDING</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor from the previous response.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Page size. Out-of-range values are clamped to 1..48.<br>**Default**: <code>24</code> |
| <code>q</code> | <code>str \| None</code> | Keyword search against market titles. At most 64 characters before whitespace trimming.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketsExploreResponse](xinsider_com0/models/api_v1_markets_explore_response.py), [ExploreMarketsErrorBody](xinsider_com0/errors/explore_markets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketsExploreResponse](xinsider_com0/models/api_v1_markets_explore_response.py)</code> -- Grouped market discovery results

**On `Failure`**: `error` is <code>[ExploreMarketsErrorBody](xinsider_com0/errors/explore_markets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_edge_hunter(*, view: ViewOrStr | None = View.BOARD, category: str | None = None, cohort: CohortGetEdgeHunterOrStr | None = None, admission: AdmissionGetEdgeHunterOrStr | None = None, min_grade: MinGradeVariantEjgovvOrStr | None = None, limit: int | None = 20, cursor: str | None = None, horizon_hours: int | None = None, kind: KindSportsOrStr | None = None, sports: list[str] | None = None, leagues: list[str] | None = None, market_types: list[str] | None = None, condition_ids: list[str] | None = None, event_slugs: list[str] | None = None, series_slugs: list[str] | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1EdgeHunterResponse, GetEdgeHunterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Max-only canonical Edge Hunter API with board, signals and observations views. An active Pro credential receives 403 forbidden with reason max_plan_required. Default board admission and ordering remain compatible: B grade floor, 30-row cap, 48-hour kickoff horizon, full Max projection and both current outcome quotes. Board outcomes include nullable token_id; the full signal includes nullable backed token_id, ranked_at copied from the frozen signal_created_at, and the existing aggregate category_skill evidence. Quote ts/validated_at and metadata_updated_at retain their separate meanings; none is wallet entry cost. Board quotes read verified display-price and websocket caches only, with no inline provider request or request-triggered REST refresh. Uncached outcomes remain null; retained quotes keep their original observation clock and existing retention bound. Board category, min_grade and limit are configurable; horizon clamps 1..48 and cap clamps 1..30. total counts selected admitted rows before the cap. Signals exposes full ranked records and category-skill/source evidence with default B grade floor, 12-hour horizon (clamp 1..48), page limit 20 (clamp 1..100) and cursor. Observations requires wider_holder, in_play or emerging_pile and retains full records, verified token IDs, midpoint price marks, holder/provider/directional clocks, snapshot_as_of, degraded, degradation_reasons, coverage and source-generation/category funnel evidence. Required degradation_reasons records each operational cause with canonical sport or null for generation-wide evidence, and is empty only for a healthy generation. For sports and esports reads, the first four coverage counts stay global across cohort/category/selectors; selected_observations counts matching rows before pagination and returned_observations equals data.length. An unmappable legacy category retains its zero-work empty generation with all coverage counts zero and no degradation reasons, without reading the all-sports cache. Intentional capacity_limited input, the one-page holder bound (holder_scan_complete=false, counted in coverage.incomplete_holder_markets) and board_upcoming_status=not_configured do not by themselves degrade a generation. Reconciled terminals prove accounting, not complete holder coverage. Observation horizon stays 48 hours with 12-hour in-play kickoff lookback and 30-second live snapshot ceiling. In-play additionally requires a coherent nonfuture original live-source clock no older than 30 seconds at publication and every served reuse; compute and missed-pass grace never renew that clock. Provider-confirmed live membership is observed independently of rendered scores, quotes and holder enrichment. UI refresh-marker expiry or score invalidation alone does not invalidate a separately observed provider membership. Explicit provider-source invalidation or an invalid, incomplete, future, expired or missing source remains unavailable. When one scheduled observation refresh misses its deadline, other cohorts may keep serving the last snapshot for up to 45 more seconds, with its age in meta.cache_age_s and its completion time in snapshot_as_of; a second missed refresh in a row returns 503 read_model_warming. An expired in-play source returns 503 read_model_warming even within generation grace. Funnel diagnostics describe the warmed generation/category accounting rather than the selected league/type/ID input census. admission=most_held_48h with cohort=wider_holder opts in to the most-held selection instead of the default one: per sport, up to 8 markets kicking off within 48 hours, most graded holders first, then volume, then soonest kickoff, at most 4 per event, recomputed every refresh; every row carries admitted_by most_held_48h, the response echoes admission, and funnel, coverage and degradation describe that selection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_edge_hunter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1EdgeHunterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEdgeHunterErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_edge_hunter()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1EdgeHunterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEdgeHunterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>view</code> | <code>[ViewOrStr](xinsider_com0/models/enums/view.py) \| None</code> | Response mode. board preserves the full quoted board; signals exposes ranked records and category evidence; observations exposes cohort measurements and accountable funnel evidence. Defaults to board.<br>**Default**: <code>View.BOARD</code> |
| <code>category</code> | <code>str \| None</code> | Legacy canonical bucket alias, now accepted in every view. Provider aliases canonicalize: NFL reaches Football and EPL reaches Soccer. Use leagues for a league-specific selection. An unmappable non-sport category returns an empty result and echoes category non_sport. Combines with other selection axes using AND.<br>**Default**: <code>None</code> |
| <code>cohort</code> | <code>[CohortGetEdgeHunterOrStr](xinsider_com0/models/enums/cohort_get_edge_hunter.py) \| None</code> | Required for view=observations; wider_holder, in_play or emerging_pile. Rejected for board and signals. wider_holder covers pregame markets that view=signals does not list at its widest selection (horizon_hours=48, min_grade=B, no selector), so until kickoff a market is read in one view or the other. A market view=signals lists leaves wider_holder as primary_slate_candidate, and is a wider_holder candidate again in the first refresh after view=signals stops listing it; signals_as_of names the view=signals snapshot each refresh read. Each refresh evaluates at most 8 markets per sport and cohort, wider_holder by soonest kickoff (most graded holders first among equal kickoffs) and in_play by most graded holders, so a market among a sport's 8 soonest stays evaluated until its game starts. wider_holder also evaluates up to 8 more markets per sport that kick off within 24 hours, most graded holders first, so the most-held markets appear up to a day before kickoff. Each of these keeps its place in later refreshes until its game starts while its holder page still shows a card or could not be read, so a more-held market waits for a free place instead of displacing it. Each row's admitted_by names its place, most_held or soonest_kickoff. The rest count in coverage.capacity_limited_markets. Emerging pile is a wider-holder projection with sharp_pct in [0.75,0.85), complete holder scans and future kickoff, not an independent population or arrival history.<br>**Default**: <code>None</code> |
| <code>admission</code> | <code>[AdmissionGetEdgeHunterOrStr](xinsider_com0/models/enums/admission_get_edge_hunter.py) \| None</code> | Opt-in admission rule for view=observations with cohort=wider_holder; rejected for every other view and cohort. most_held_48h returns the most-held selection instead of the default one: per sport, up to 8 wider_holder markets kicking off within 48 hours, most graded holders first, then most volume, then soonest kickoff, at most 4 per event. It is recomputed every refresh and keeps no place, so a more-held market displaces a less-held one; markets view=signals lists stay excluded. Every row carries admitted_by most_held_48h, including a market the default selection also evaluates, and the response echoes admission. funnel, coverage, degraded and degradation_reasons describe this selection: a wider_holder candidate it did not take counts as capacity_limited. Its markets that no default place covers are read after every default market, at most once per 10 minutes, so a row can rest on a holder page up to 15 minutes old (holder_snapshot_at). Omit for the default selection. Cursors and ETags bind it.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeVariantEjgovvOrStr](xinsider_com0/models/enums/min_grade_variant_ejgovv.py) \| None</code> | Board and signals: S, A or B, default B. Requires a piled-side holder at the selected grade floor or better, without removing other holders. Rejected for observations.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Board row cap defaults to 30 and clamps integer values to 1..30; total counts selected admitted rows before the cap. Signals and observations page size defaults to 20 and clamps to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque canonical Edge Hunter cursor from next_cursor. Bound to view, every normalized selection axis, grade/horizon where applicable, source snapshot and ordering; observations also bind cohort, admission and emerging cutoff. Changed selections or replaced snapshots return cursor_expired. Rejected in board.<br>**Default**: <code>None</code> |
| <code>horizon_hours</code> | <code>int \| None</code> | Kickoff window for board (default 48) or signals (default 12). Integer values clamp to 1..48. Rejected for observations, whose pre-game universe is fixed at 48 hours with a 12-hour in-play kickoff lookback.<br>**Default**: <code>None</code> |
| <code>kind</code> | <code>[KindSportsOrStr](xinsider_com0/models/enums/kind_sports.py) \| None</code> | All views: sports excludes the Esports bucket; esports selects only Esports. Omit for both. Combines with other selections using AND. Selected reads echo normalized selection and require frozen metadata readiness.<br>**Default**: <code>None</code> |
| <code>sports</code> | <code>list&#91;str&#93; \| None</code> | Canonical sport buckets, including Esports and Table Tennis, matched case-insensitively. Unknown names and league aliases such as NFL are rejected in sports; use category for legacy bucket aliases or leagues for exact league selection. Omission covers every sport admitted by the selected view. All views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and ETags.<br>**Default**: <code>None</code> |
| <code>leagues</code> | <code>list&#91;str&#93; \| None</code> | Normalized machine/provider league identities, such as nfl, cfb, nba, epl, cs2, lol, dota2 or valorant. Known wire/tag aliases normalize; other provider keys match exact lowercase identity. This is separate from category: category=NFL selects Football, while leagues=nfl selects NFL only. Read market_context.league for authoritative values. All views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and ETags.<br>**Default**: <code>None</code> |
| <code>market_types</code> | <code>list&#91;str&#93; \| None</code> | Exact provider sports_market_type values. This is an open provider taxonomy, distinct from exact market IDs. Read market_context.market_type; missing selected metadata excludes the row. All views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and ETags.<br>**Default**: <code>None</code> |
| <code>condition_ids</code> | <code>list&#91;str&#93; \| None</code> | Exact market selections. Raw provider condition IDs and the existing mkt_-prefixed aliases normalize to raw IDs. Unknown well-formed IDs return an empty result. All views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and ETags.<br>**Default**: <code>None</code> |
| <code>event_slugs</code> | <code>list&#91;str&#93; \| None</code> | Exact provider event slugs. Use event_slug returned on the row; no title or slug-prefix guessing. All views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and ETags.<br>**Default**: <code>None</code> |
| <code>series_slugs</code> | <code>list&#91;str&#93; \| None</code> | Exact provider series slugs. Read market_context.series_slug; a missing selected series excludes the row. All views. Repeat this query key or put comma-separated values inside a value. Values normalize, sort and deduplicate; at most 100 supplied values before deduplication. Values within this axis match OR; different selected axes match AND. An empty selection is invalid. Filtering precedes the board cap or advanced pagination and is bound to advanced cursors and ETags.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Set to strict to reject unsupported query names. By default, unknown query names are ignored and reported in X-Query-Ignored.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional validator for view=signals or view=observations only. A semantic match returns 304 with no body. The default board does not emit ETag or return 304.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1EdgeHunterResponse](xinsider_com0/models/unions/api_v1_edge_hunter_response.py), [GetEdgeHunterErrorBody](xinsider_com0/errors/get_edge_hunter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1EdgeHunterResponse](xinsider_com0/models/unions/api_v1_edge_hunter_response.py)</code> -- One of the full board, ranked signals collection or cohort observations collection, selected by view. ETag is emitted only for advanced views; Cache-Control is private, no-cache for both advanced views.

**On `Failure`**: `error` is <code>[GetEdgeHunterErrorBody](xinsider_com0/errors/get_edge_hunter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_market_candles(condition_id: str, *, resolution: ResolutionGetMarketCandlesOrStr | None = ResolutionGetMarketCandles._1D, from_: int | None = None, to: int | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketCandlesResponse, GetMarketCandlesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provider-first bucketed OHLC price candles for a market's outcome tokens, derived from our stored copy of the Polymarket CLOB prices-history series (the same series the market-detail chart renders; covers open and resolved markets). Because the stored data is daily, a 1d bucket typically carries one point so its open/high/low/close all equal that day's close; 1w aggregates real OHLC across the observed daily closes. No intraday fidelity is fabricated. Query field names and recognized values are URL-decoded; duplicate recognized fields use the last value and unknown fields are ignored. When both bounds are present, from must be less than or equal to to; malformed or inverted bounds answer 400.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_market_candles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketCandlesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketCandlesErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_market_candles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketCandlesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketCandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Market condition ID. Accepts the raw provider-backed condition_id returned by /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1 responses. |
| <code>resolution</code> | <code>[ResolutionGetMarketCandlesOrStr](xinsider_com0/models/enums/resolution_get_market_candles.py) \| None</code> | Bucketing granularity. 1d aggregates by UTC calendar day, 1w by ISO week (Monday 00:00 UTC start). Defaults to 1d.<br>**Default**: <code>ResolutionGetMarketCandles._1D</code> |
| <code>from_</code> | <code>int \| None</code> | Exclusive lower bound as a URL-decoded unix timestamp in seconds; points at or before this timestamp are omitted (the underlying daily snapshot read filters bucket_start > from). If to is also present, from must be less than or equal to to. Note: for resolution=1w a surviving mid-week point can yield a weekly candle whose t (Monday 00:00 UTC) precedes from.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>int \| None</code> | Inclusive upper bound as a URL-decoded unix timestamp in seconds; points after this timestamp are omitted. If from is also present, from must be less than or equal to to.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketCandlesResponse](xinsider_com0/models/api_v1_market_candles_response.py), [GetMarketCandlesErrorBody](xinsider_com0/errors/get_market_candles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketCandlesResponse](xinsider_com0/models/api_v1_market_candles_response.py)</code> -- Provider-first market candles

**On `Failure`**: `error` is <code>[GetMarketCandlesErrorBody](xinsider_com0/errors/get_market_candles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_market_context_markdown(condition_id: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, GetMarketContextMarkdownErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Authenticated, self-contained Polymarket market evidence document. Renders the same typed data as the market snapshot with trust included: identity, outcome labels and tokens, cached quotes, liquidity, live sports, and per-source freshness or unavailable reasons. Provider text is encoded as indented JSON data. Accepts raw or mkt_-prefixed condition IDs. Unknown markets return 404. No ETag or conditional requests; use the snapshot JSON route for those.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_market_context_markdown("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketContextMarkdownErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_market_context_markdown("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketContextMarkdownErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Market condition ID. Accepts the raw provider-backed condition_id returned by /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1 responses. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;str, [GetMarketContextMarkdownErrorBody](xinsider_com0/errors/get_market_context_markdown_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Market evidence document (Markdown)

**On `Failure`**: `error` is <code>[GetMarketContextMarkdownErrorBody](xinsider_com0/errors/get_market_context_markdown_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_market_flow(condition_id: str, *, timeframe: TimeframeOrStr | None = Timeframe._24H, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketFlowResponse, GetMarketFlowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Canonical since #16312; GET /api/v1/market/{condition_id}/intel is its deprecated alias and serves the same body under object market_intel. One market's flow and top positions: the signed flow of every tracked large trade in the window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell volumes, and the top five graded trader positions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_market_flow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketFlowErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_market_flow("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketFlowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Market condition ID. Accepts the raw provider-backed condition_id returned by /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses. |
| <code>timeframe</code> | <code>[TimeframeOrStr](xinsider_com0/models/enums/timeframe.py) \| None</code> | Lookback window for whale flow aggregation.<br>**Default**: <code>Timeframe._24H</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketFlowResponse](xinsider_com0/models/api_v1_market_flow_response.py), [GetMarketFlowErrorBody](xinsider_com0/errors/get_market_flow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketFlowResponse](xinsider_com0/models/api_v1_market_flow_response.py)</code> -- One market's flow and top positions

**On `Failure`**: `error` is <code>[GetMarketFlowErrorBody](xinsider_com0/errors/get_market_flow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_market_holders(condition_id: str, *, outcome: OutcomeGetMarketHoldersOrStr | None = OutcomeGetMarketHolders.ALL, min_grade: MinGradeVariantEjgovvOrStr | None = MinGradeVariantEjgovv.B, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketHoldersResponse, GetMarketHoldersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The graded holder roster of one market, the list a Pick of the Day shows for its market, for any Polymarket market: every S/A/B wallet with open shares on either outcome, from a complete provider holder scan, each with its shares, Polymarket's own currentValue for the leg, its grade, its win record in the market's category, and its badges. Both outcomes are listed; a wallet holding both is listed once on its net side. Ordered by current_value_usd DESC, then shares DESC, then address. The roster is computed at most once a minute per market and shared by every caller; a page is cut from that roster, so paging is cheap and `total` is exact. An answer whose scan saw no wallet at all (`scan.wallet_count` 0), on an open market before its end date, is kept for up to an hour while no trade in that market is seen after the scan; `meta.cache_age_s` gives its age. The route never widens past the graded cohort: `scan.wallet_count` reports every wallet the walk saw, graded or not. An incomplete, unstable or failed scan is a 503 with Retry-After, never a shorter list. Cold reads are shared per account (#28752): a request for a market with no cached roster and no cached complete scan walks Polymarket, and an account may start 6 such walks a minute, in bursts of up to 400. Over that share the answer is 429 rate_limited with error.reason cold_read_limited and Retry-After, and nothing is walked; a market whose roster or scan is cached, including one another caller just read, still answers and spends no share. A complete scan in which no S, A or B wallet holds either outcome is a 200 with an empty holders list and zero totals; retrying cannot change it. The cohort is S, A and B by the wallet's current grade (`traders.latest_grade`); a C, D, F or ungraded wallet is never listed here and appears only inside `scan.wallet_count`. A count here will not match GET /api/v1/positions for the same market, and the cohort is only one of three reasons: /positions reads the `wallet_positions` mirror rather than this live provider scan, and without a `wallet` its `min_size` defaults to 100 USD, so it drops the smaller legs this route keeps. Read a difference as all three, never as a grade count. This is current state and takes no as-of parameter: the roster is at most 60 s old over a provider walk at most 180 s old (an answer with no wallet at all, at most an hour), and `scan.fetched_at` is the only timestamp on it. For a point-in-time roster, snapshot this route yourself on your own schedule; the one frozen roster the API serves is `display_holders` on GET /api/v1/pick-of-the-day, for that pick's market and backed side at publication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_market_holders("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketHoldersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketHoldersErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_market_holders("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketHoldersResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketHoldersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Market condition ID. Accepts the raw provider-backed condition_id returned by /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses. |
| <code>outcome</code> | <code>[OutcomeGetMarketHoldersOrStr](xinsider_com0/models/enums/outcome_get_market_holders.py) \| None</code> | Keep holders netting one side. `all` (default) lists both.<br>**Default**: <code>OutcomeGetMarketHolders.ALL</code> |
| <code>min_grade</code> | <code>[MinGradeVariantEjgovvOrStr](xinsider_com0/models/enums/min_grade_variant_ejgovv.py) \| None</code> | Narrow within the graded cohort: `S` keeps S, `A` keeps S and A, `B` (default) keeps S, A and B. `C`, `D` and `F` are rejected with 400: the route lists the S/A/B cohort only. The cohort is the wallet's current grade (`traders.latest_grade`), so no value here reaches a C, D, F or ungraded holder; those are counted only in `scan.wallet_count`. `min_grade=D` on GET /api/v1/positions does return C and D, which is one of the three reasons the two routes' counts differ for the same market.<br>**Default**: <code>MinGradeVariantEjgovv.B</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum holders per page. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor from the previous response's next_cursor. New cursors carry an absolute next offset bound to normalized condition_id, outcome and effective min_grade, so limit can change without skipping or repeating rows on the same roster. Different market/filter bindings return 400 bad_request with param=cursor; omitted filters match all/B and mkt_-prefixed IDs match their raw condition_id. Page-only cursors from before 2026-10-02 are no longer accepted and return 400 bad_request with param=cursor; restart without a cursor. A cursor remains valid across roster refreshes, which can still repeat or skip holders as the live roster changes.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketHoldersResponse](xinsider_com0/models/api_v1_market_holders_response.py), [GetMarketHoldersErrorBody](xinsider_com0/errors/get_market_holders_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketHoldersResponse](xinsider_com0/models/api_v1_market_holders_response.py)</code> -- One page of the market's graded holder roster.

**On `Failure`**: `error` is <code>[GetMarketHoldersErrorBody](xinsider_com0/errors/get_market_holders_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_market_intel(condition_id: str, *, timeframe: TimeframeOrStr | None = Timeframe._24H, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketIntelResponse, GetMarketIntelErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated since #16312: use GET /api/v1/market/{condition_id}/flow, which serves the same body under object market_flow. This path stays live until its sunset on 2027-02-01 (#29351), keeps object market_intel, and answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code endpoint_retired. One market's flow and top positions: the signed flow of every tracked large trade in the window (net_flow_usd and its YES or NO direction), the large-trade count, gross buy and sell volumes, and the top five graded trader positions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_market_intel("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketIntelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketIntelErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_market_intel("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketIntelResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketIntelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Market condition ID. Accepts the raw provider-backed condition_id returned by /api/v1/markets/search or the mkt_-prefixed market.id emitted by V1 responses. |
| <code>timeframe</code> | <code>[TimeframeOrStr](xinsider_com0/models/enums/timeframe.py) \| None</code> | Lookback window for whale flow aggregation.<br>**Default**: <code>Timeframe._24H</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketIntelResponse](xinsider_com0/models/api_v1_market_intel_response.py), [GetMarketIntelErrorBody](xinsider_com0/errors/get_market_intel_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketIntelResponse](xinsider_com0/models/api_v1_market_intel_response.py)</code> -- Market intelligence

**On `Failure`**: `error` is <code>[GetMarketIntelErrorBody](xinsider_com0/errors/get_market_intel_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_market_snapshot(condition_id: str, *, expand: list[Expand0XinsiderComMarketsApiOrStr] | None = None, expand_query: list[ExpandGetMarketSnapshotOrStr] | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketSnapshotResponse, GetMarketSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provider-first market card snapshot with canonical identity, outcome labels, cached top-of-book when available, liquidity, live sports context, and explicit freshness/unavailable states.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.get_market_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketSnapshotResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketSnapshotErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.get_market_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketSnapshotResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMarketSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>condition_id</code> | <code>str</code> | Market condition ID. Accepts the raw provider-backed condition_id returned by /api/v1/markets/search or /api/v1/markets/explore, or the mkt_-prefixed market.id emitted by V1 responses. |
| <code>expand</code> | <code>list&#91;[Expand0XinsiderComMarketsApiOrStr](xinsider_com0/models/enums/expand0_xinsider_com_markets_api.py)&#93; \| None</code> | Backward-compatible alias for expand. Repeatable: trust.<br>**Default**: <code>None</code> |
| <code>expand_query</code> | <code>list&#91;[ExpandGetMarketSnapshotOrStr](xinsider_com0/models/enums/expand_get_market_snapshot.py)&#93; \| None</code> | Include trust metadata for current_price and spread_bps. Repeatable: trust.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketSnapshotResponse](xinsider_com0/models/api_v1_market_snapshot_response.py), [GetMarketSnapshotErrorBody](xinsider_com0/errors/get_market_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketSnapshotResponse](xinsider_com0/models/api_v1_market_snapshot_response.py)</code> -- Provider-first market snapshot

**On `Failure`**: `error` is <code>[GetMarketSnapshotErrorBody](xinsider_com0/errors/get_market_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pre_game_side_observations(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPreGameSideObservationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities. Restart pagination at page one; retired route cursors cannot be reused.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.list_pre_game_side_observations()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPreGameSideObservationsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.list_pre_game_side_observations()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPreGameSideObservationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [ListPreGameSideObservationsErrorBody](xinsider_com0/errors/list_pre_game_side_observations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPreGameSideObservationsErrorBody](xinsider_com0/errors/list_pre_game_side_observations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 410, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pre_game_sides(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPreGameSidesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart pagination at page one; retired route cursors cannot be reused.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.list_pre_game_sides()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPreGameSidesErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.list_pre_game_sides()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPreGameSidesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [ListPreGameSidesErrorBody](xinsider_com0/errors/list_pre_game_sides_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPreGameSidesErrorBody](xinsider_com0/errors/list_pre_game_sides_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 410, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sharp_money_flows(*, timeframe: TimeframeOrStr | None = Timeframe._24H, limit: int | None = 20, cursor: str | None = None, category: str | None = None, platform: PlatformAllOrStr | None = PlatformAll.ALL, min_grade: MinGradeCOrStr | None = MinGradeC.B, direction: DirectionOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketsSharpMoneyFlowsResponse, ListSharpMoneyFlowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Canonical path for ranked sharp-money flows; /api/v1/markets/smart-money-flows remains live as a deprecated byte-identical alias of it. Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow over a requested timeframe. Use this discovery endpoint to answer where sharp money is flowing before drilling into a specific market with /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor carrying the first-page as_of timestamp, normalized effective filters, ranking revision and aggregate collection revision; a changed filter or collection returns `cursor_expired` so callers request the first page again.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.list_sharp_money_flows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsSharpMoneyFlowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSharpMoneyFlowsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.list_sharp_money_flows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsSharpMoneyFlowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSharpMoneyFlowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>timeframe</code> | <code>[TimeframeOrStr](xinsider_com0/models/enums/timeframe.py) \| None</code> | Lookback window for grade-filtered whale flow aggregation.<br>**Default**: <code>Timeframe._24H</code> |
| <code>limit</code> | <code>int \| None</code> | Page size. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp, normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page again.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>platform</code> | <code>[PlatformAllOrStr](xinsider_com0/models/enums/platform_all.py) \| None</code> | Filter by source platform. all is a request-side no-op.<br>**Default**: <code>PlatformAll.ALL</code> |
| <code>min_grade</code> | <code>[MinGradeCOrStr](xinsider_com0/models/enums/min_grade_c.py) \| None</code> | Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders are excluded.<br>**Default**: <code>MinGradeC.B</code> |
| <code>direction</code> | <code>[DirectionOrStr](xinsider_com0/models/enums/direction.py) \| None</code> | Optional post-aggregate flow direction filter.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketsSharpMoneyFlowsResponse](xinsider_com0/models/api_v1_markets_sharp_money_flows_response.py), [ListSharpMoneyFlowsErrorBody](xinsider_com0/errors/list_sharp_money_flows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketsSharpMoneyFlowsResponse](xinsider_com0/models/api_v1_markets_sharp_money_flows_response.py)</code> -- Ranked market sharp-money flows

**On `Failure`**: `error` is <code>[ListSharpMoneyFlowsErrorBody](xinsider_com0/errors/list_sharp_money_flows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_smart_money_flows(*, timeframe: TimeframeOrStr | None = Timeframe._24H, limit: int | None = 20, cursor: str | None = None, category: str | None = None, platform: PlatformAllOrStr | None = PlatformAll.ALL, min_grade: MinGradeCOrStr | None = MinGradeC.B, direction: DirectionOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketsSmartMoneyFlowsResponse, ListSmartMoneyFlowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ranks sports and esports markets (#27306) by absolute net S/A/B-grade whale flow over a requested timeframe. Use this discovery endpoint to answer where sharp money is flowing before drilling into a specific market with /api/v1/market/{condition_id}/flow. Pagination is anchored by an opaque cursor carrying the first-page as_of timestamp, normalized effective filters, ranking revision and aggregate collection revision; a changed filter or collection returns `cursor_expired` so callers request the first page again. Deprecated alias of GET /api/v1/markets/sharp-money-flows, kept live until its sunset on 2027-02-01 (#29351); every response carries `Deprecation: @1783276950` (RFC 9745, 2026-07-05T18:42:30Z) and a `Link` to the successor (`rel="successor-version"`) and to the versioning policy (`rel="deprecation"`). `Sunset: Mon, 01 Feb 2027 00:00:00 GMT` (RFC 8594) names that date, after which the path answers 410 Gone with error.code endpoint_retired.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.list_smart_money_flows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsSmartMoneyFlowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSmartMoneyFlowsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.list_smart_money_flows()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsSmartMoneyFlowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSmartMoneyFlowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>timeframe</code> | <code>[TimeframeOrStr](xinsider_com0/models/enums/timeframe.py) \| None</code> | Lookback window for grade-filtered whale flow aggregation.<br>**Default**: <code>Timeframe._24H</code> |
| <code>limit</code> | <code>int \| None</code> | Page size. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque cursor from previous response's next_cursor. Encodes the first-page as_of timestamp, normalized effective filters, ranking and aggregate collection revisions, plus the last row's absolute net flow and condition_id. A changed filter or collection returns cursor_expired; request the first page again.<br>**Default**: <code>None</code> |
| <code>category</code> | <code>str \| None</code> | Filter by market category (case-insensitive). A canonical bucket name (e.g. Basketball) matches every provider member that folds into it (NBA, WNBA, NCAAB); a raw provider value also resolves to its bucket. Sports and esports only (#27306): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>platform</code> | <code>[PlatformAllOrStr](xinsider_com0/models/enums/platform_all.py) \| None</code> | Filter by source platform. all is a request-side no-op.<br>**Default**: <code>PlatformAll.ALL</code> |
| <code>min_grade</code> | <code>[MinGradeCOrStr](xinsider_com0/models/enums/min_grade_c.py) \| None</code> | Minimum latest trader grade included in the flow. Default B means S/A/B only; unranked traders are excluded.<br>**Default**: <code>MinGradeC.B</code> |
| <code>direction</code> | <code>[DirectionOrStr](xinsider_com0/models/enums/direction.py) \| None</code> | Optional post-aggregate flow direction filter.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketsSmartMoneyFlowsResponse](xinsider_com0/models/api_v1_markets_smart_money_flows_response.py), [ListSmartMoneyFlowsErrorBody](xinsider_com0/errors/list_smart_money_flows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketsSmartMoneyFlowsResponse](xinsider_com0/models/api_v1_markets_smart_money_flows_response.py)</code> -- Ranked market sharp-money flows

**On `Failure`**: `error` is <code>[ListSmartMoneyFlowsErrorBody](xinsider_com0/errors/list_smart_money_flows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sports_edge_observations(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSportsEdgeObservationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET /api/v1/edge-hunter?view=observations with Max to retain the full records and advanced query capabilities. Restart pagination at page one; retired route cursors cannot be reused.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.list_sports_edge_observations()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSportsEdgeObservationsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.list_sports_edge_observations()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSportsEdgeObservationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [ListSportsEdgeObservationsErrorBody](xinsider_com0/errors/list_sports_edge_observations_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSportsEdgeObservationsErrorBody](xinsider_com0/errors/list_sports_edge_observations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 410, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sports_edge_signals(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListSportsEdgeSignalsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retired permanently. Authenticated requests return 410 endpoint_retired and no sports data. Use GET /api/v1/edge-hunter?view=signals with Max to retain the full records and advanced query capabilities. Restart pagination at page one; retired route cursors cannot be reused.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.list_sports_edge_signals()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSportsEdgeSignalsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.list_sports_edge_signals()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSportsEdgeSignalsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [ListSportsEdgeSignalsErrorBody](xinsider_com0/errors/list_sports_edge_signals_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListSportsEdgeSignalsErrorBody](xinsider_com0/errors/list_sports_edge_signals_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 410, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_markets(q: str, *, limit: int | None = 20, cursor: str | None = None, status: StatusActiveAllOrStr | None = StatusActiveAll.ALL, category: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1MarketsSearchResponse, SearchMarketsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search prediction markets by keyword. Returns representative market matches with status, category, and platform metadata. Cursor pagination advances over grouped market results rather than raw sub-market rows. Returns sports and esports markets only (#27411).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.markets.with_raw_response.search_markets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchMarketsErrorBody
```

**Async**

```python
result = await async_client.markets.with_raw_response.search_markets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1MarketsSearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchMarketsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>q</code> | <code>str</code> | Search query. Must be 1-512 characters before whitespace trimming and non-empty after trimming. |
| <code>limit</code> | <code>int \| None</code> | Maximum number of matching markets to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusActiveAllOrStr](xinsider_com0/models/enums/status_active_all.py) \| None</code> | Filter by market status. A market is closed once Polymarket has closed trading or it has resolved, and active otherwise; all returns both.<br>**Default**: <code>StatusActiveAll.ALL</code> |
| <code>category</code> | <code>str \| None</code> | Filter by category. Sports and esports only (#27411): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1MarketsSearchResponse](xinsider_com0/models/api_v1_markets_search_response.py), [SearchMarketsErrorBody](xinsider_com0/errors/search_markets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1MarketsSearchResponse](xinsider_com0/models/api_v1_markets_search_response.py)</code> -- Search results

**On `Failure`**: `error` is <code>[SearchMarketsErrorBody](xinsider_com0/errors/search_markets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Onboarding

> Source: [Onboarding](xinsider_com0/apis/onboarding.py)

<details>
<summary><code>def register_agent(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1AgentsRegisterResponse, RegisterAgentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Self-serve agent onboarding: no account, no request body, no human step. Returns a sandbox API key (oxi_sk_test_...) and the path to live access. The key works only on the sandbox server (https://0xinsider.com/sandbox/api/v1), where it is optional: send it as Authorization: Bearer to exercise the credential path, and the sandbox answers a malformed key with the production 401. Nothing is stored, so the key cannot be listed or revoked and does not expire; register again for a new one. The live API answers a sandbox key with 401 invalid_api_key and error.reason sandbox_api_key. Live data needs an account with an active Pro subscription, and either an oxi_sk_live_ key from https://0xinsider.com/developers or an OAuth access token (https://0xinsider.com/auth.md). The request body is not read.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.onboarding.with_raw_response.register_agent()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1AgentsRegisterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterAgentErrorBody
```

**Async**

```python
result = await async_client.onboarding.with_raw_response.register_agent()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1AgentsRegisterResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterAgentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1AgentsRegisterResponse](xinsider_com0/models/api_v1_agents_register_response.py), [RegisterAgentErrorBody](xinsider_com0/errors/register_agent_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1AgentsRegisterResponse](xinsider_com0/models/api_v1_agents_register_response.py)</code> -- A new sandbox key. Every call returns a different key, with Cache-Control: private, no-store.

**On `Failure`**: `error` is <code>[RegisterAgentErrorBody](xinsider_com0/errors/register_agent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PickOfTheDayApi

> Source: [PickOfTheDayApi](xinsider_com0/apis/pick_of_the_day_api.py)

<details>
<summary><code>def get_pick_of_the_day(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1PickOfTheDayResponse, GetPickOfTheDayErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns entitled published picks for the current product day. Pro includes five selections in total: the designated free selection and the first four non-free selections in publication order. Max opens every available selection, up to twenty-five. A day can include multiple selections from the same game. Same-game picks share exposure and need not be independent; retain each `pick_id` instead of deduplicating by game. Both read resolved picks. Publication prices and backing are frozen; a prior day never appears here, so use the archive.

Stable `pick_id` values identify selections. `publication_order` describes presentation and `is_free_selection` describes access; neither is a quality rating. Standing selections retain their identity, slot, and release schedule. Later additions fill available slots. Historical IDs, order, and proof bytes remain unchanged.

Unauthorized unresolved selections appear only as identity-free `locked_picks` containing `pick_rank` and `required_tier`. When only locked selections are published, HTTP 200 carries `state=none`, `picks=[]`, `pick_count=0`, and an Upgrade to Max message. Proof warming applies only to entitled picks.

`scheduled_picks` contains only entitled slots and retains required `release_at` and `kickoff`. Unauthorized scheduled selections expose no game identity or release time.

When no active pick is available, including after cancelled recommendations are withdrawn, HTTP 404 carries `error.code="not_found"` and `error.reason="pick_not_released"`. Branch on the reason and schedule one request using `Retry-After` or `error.retry_at` instead of polling. This advisory retry does not reveal an unauthorized game's release time.

Final sporting scores are retained for resolved picks after the event is confirmed ended and both sides have verified scores. A result without a verified final stays unavailable; a win/loss outcome alone does not establish a sporting score. Existing sports_context fields and return calculations are unchanged.

Withdrawn picks are excluded from current and dated recommendations, the archive, and its statistics, even after market settlement. The public ledger retains every published commitment under its original identity and proof bytes. Provider settlement still determines the recorded result. Request and response fields are unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayErrorBody
```

**Async**

```python
result = await async_client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1PickOfTheDayResponse](xinsider_com0/models/api_v1_pick_of_the_day_response.py), [GetPickOfTheDayErrorBody](xinsider_com0/errors/get_pick_of_the_day_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1PickOfTheDayResponse](xinsider_com0/models/api_v1_pick_of_the_day_response.py)</code> -- Today's entitled Pick of the Day slate, or an identity-free locked response when no entitled picks are published.

**On `Failure`**: `error` is <code>[GetPickOfTheDayErrorBody](xinsider_com0/errors/get_pick_of_the_day_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pick_of_the_day_archive(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1PickOfTheDayArchiveResponse, GetPickOfTheDayArchiveErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns published picks that have not been withdrawn, with their outcome, modeled return, unit score, closing-line value, and cumulative record. Resolved game details and results are public. For unauthorized unresolved selections, game identity, category, image, publication time, and backed facts are omitted; `required_tier` and `backed_side_locked` provide an upgrade action. Pro includes the designated free selection and the first four non-free selections in publication order, five in total. Max opens every available selection, up to twenty-five.

Stable `pick_id` values identify selections. Historical picks retain their original IDs, order, and proof bytes. `publication_order` describes presentation and `is_free_selection` records access designation; neither is a quality rating. New selections use a neutral presentation order, while standing selections retain their identity, slot, and release schedule.

Each row carries measured CLV or the reason it was not measured. Coverage is the share of resolved picks published before kickoff that have measured CLV. A post-kickoff publication is `not_applicable`.

Withdrawn recommendations are excluded from archive rows, daily counts, and all track-record statistics, including CLV, financial aggregates, and the cumulative series. Later market settlement does not restore them to the archive. The public ledger retains every published commitment under its original pick_id and proof bytes. Request and response fields are unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day_archive()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayArchiveResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayArchiveErrorBody
```

**Async**

```python
result = await async_client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day_archive()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayArchiveResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayArchiveErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1PickOfTheDayArchiveResponse](xinsider_com0/models/api_v1_pick_of_the_day_archive_response.py), [GetPickOfTheDayArchiveErrorBody](xinsider_com0/errors/get_pick_of_the_day_archive_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1PickOfTheDayArchiveResponse](xinsider_com0/models/api_v1_pick_of_the_day_archive_response.py)</code> -- Pick of the Day track record

**On `Failure`**: `error` is <code>[GetPickOfTheDayArchiveErrorBody](xinsider_com0/errors/get_pick_of_the_day_archive_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pick_of_the_day_ledger(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1PickOfTheDayLedgerResponse, GetPickOfTheDayLedgerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the pre-game commitment for every published pick, so the public track record can be checked by someone who was not watching when the pick dropped.

One entry per (pick_date, pick_rank), ascending by pick_date then pick_rank, in one of three states. `sealed` is an unresolved pick: the hash, the algorithm, the seal instant, and nothing that states a side or a price. `opened` is a settled pick: the nonce and the exact canonical payload the hash was taken over. `uncommitted` is a pick with no commitment -- published before the scheme existed, or one that reached kickoff unsealed -- named rather than omitted.

To verify an opened entry: serialize nothing. Take the bytes of the `payload` object exactly as received, append the `commitment_nonce` decoded from hex, and sha256 the result; it equals `commitment_hash`. The payload is canonical JSON -- keys sorted by UTF-8 byte value, no insignificant whitespace, decimals as strings at full stored precision, timestamps whole-second UTC with a literal Z -- and it is served byte for byte as it was hashed.

This is a proof contract, not the archive's display contract: nothing here is formatted for rendering, so an entry changes only when the pick does. Unresolved ledger entries omit game identity and kickoff; sealed_at remains public commitment provenance. A commitment is never written after kickoff and never rewritten by an outcome correction; `resolved_at` moving under an unchanged `commitment_hash` is a corrected market re-mapping an already-settled pick.

Withdrawal from current recommendations or the product archive does not remove a published ledger entry. The ledger retains every published commitment under its original identity and proof bytes; canonical market settlement still determines the recorded result.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day_ledger()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayLedgerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayLedgerErrorBody
```

**Async**

```python
result = await async_client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day_ledger()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayLedgerResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayLedgerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1PickOfTheDayLedgerResponse](xinsider_com0/models/api_v1_pick_of_the_day_ledger_response.py), [GetPickOfTheDayLedgerErrorBody](xinsider_com0/errors/get_pick_of_the_day_ledger_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1PickOfTheDayLedgerResponse](xinsider_com0/models/api_v1_pick_of_the_day_ledger_response.py)</code> -- Pick of the Day commitment ledger

**On `Failure`**: `error` is <code>[GetPickOfTheDayLedgerErrorBody](xinsider_com0/errors/get_pick_of_the_day_ledger_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pick_of_the_day_ledger_entry(pick_id: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry, GetPickOfTheDayLedgerEntryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Public read of one published pick by its stable decimal-string pick_id. Same proof gating, canonical bytes, ETag and integrity failures as the ledger. Invalid ids return 400; absent or unpublished picks return 404. Withdrawal from recommendations or the archive does not remove a published ledger entry.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day_ledger_entry("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayLedgerEntryErrorBody
```

**Async**

```python
result = await async_client.pick_of_the_day_api.with_raw_response.get_pick_of_the_day_ledger_entry(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPickOfTheDayLedgerEntryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>pick_id</code> | <code>str</code> | Stable positive pick row id as canonical decimal text. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry](xinsider_com0/models/api_v1_pick_of_the_day_ledger_response_get_pick_of_the_day_ledger_entry.py), [GetPickOfTheDayLedgerEntryErrorBody](xinsider_com0/errors/get_pick_of_the_day_ledger_entry_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry](xinsider_com0/models/api_v1_pick_of_the_day_ledger_response_get_pick_of_the_day_ledger_entry.py)</code> -- Pick of the Day commitment ledger

**On `Failure`**: `error` is <code>[GetPickOfTheDayLedgerEntryErrorBody](xinsider_com0/errors/get_pick_of_the_day_ledger_entry_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 408, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Positions

> Source: [Positions](xinsider_com0/apis/positions.py)

<details>
<summary><code>def list_positions(*, limit: int | None = 20, cursor: str | None = None, consistency: ConsistencyOrStr | None = Consistency.LIVE, min_size: float | None = 100.0, category: str | None = None, condition_id: str | None = None, wallet: list[str] | None = None, wallet_query: list[str] | None = None, min_grade: MinGradeOrStr | None = None, side: SideListPositionsOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1PositionsResponse, ListPositionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current positions-board feed backed by the wallet_positions mirror. Ordered by current_value_usd DESC with deterministic (wallet, condition_id, outcome_index) tiebreakers. Pre-reconcile rows (current_value_usd IS NULL) are excluded. Positions on resolved markets are excluded: a position leaves the feed when its market resolves, so a condition_id read of a resolved market returns no rows. Positions on markets outside sports and esports are excluded on every read, the board and wallet reads included. Cursor-paginated. Every filter pushes into SQL. Deep cursor pages cost the same as the first page: the value bounds and the cursor are index conditions, so a page never rescans the feed from the top. With wallet, the same feed is read for one wallet or a book of up to 25 wallets from each wallet's own ordered index range, so the pages are that wallet's complete reconciled binary open positions on sports and esports markets and the cost is the page, never the board. min_size defaults to 100 on the board read, so a request with no wallet and no min_size drops positions valued under 100 USD; with wallet it defaults to 0 instead. Send min_size=0 to include every reconciled position. What a wallet read does not return: positions with shares at 0 (closed), positions on resolved markets (redeemable or already redeemed), positions on markets outside sports and esports, rows the reconciler has not valued yet (current_value_usd IS NULL), and non-binary outcomes; per-row last_reconciled_at and freshness say how old each valuation is. Each row also carries additive `exact` source atoms as decimal strings with unit, scale and basis metadata; parse those values with decimal-safe arithmetic and do not reconstruct them from the display-safe numeric fields. The response adds a top-level `data_quality` object beside `data`, with positions, trader, and market groups owned by `wallet_positions.last_reconciled_at|updated_at`, `traders.last_synced`, and `market_canonical.last_refreshed_at`. Its stored clocks are part of the ETag; `meta` continues to hold transport cache facts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.positions.with_raw_response.list_positions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPositionsErrorBody
```

**Async**

```python
result = await async_client.positions.with_raw_response.list_positions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PositionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of current positions to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>consistency</code> | <code>[ConsistencyOrStr](xinsider_com0/models/enums/consistency.py) \| None</code> | live (default) reads the current value-ordered board. snapshot requires wallet and freezes up to 500 matching rows and 2 MB for up to five minutes. Keep consistency=snapshot and the same effective filters on every page; changing filters returns 400. A new first page from the same API key replaces its prior snapshot; replacement or expiry returns cursor_expired.<br>**Default**: <code>Consistency.LIVE</code> |
| <code>min_size</code> | <code>float \| None</code> | Minimum current position value in USD. Defaults to 100 when omitted, or to 0 when wallet is present; send 0 to include every reconciled position.<br>**Default**: <code>100.0</code> |
| <code>category</code> | <code>str \| None</code> | Exact match against provider-backed market_canonical.category. Sports and esports only (#27311): a category outside them returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>condition_id</code> | <code>str \| None</code> | Scope to one market. Accepts the raw provider condition_id or the mkt_-prefixed market id emitted by V1 responses. Combine with min_size=0 for every reconciled position in that market; an unknown id or a resolved market returns []. A market outside sports and esports returns 404 not_found with error.reason=market_out_of_scope (#27311). Without condition_id the board and wallet reads list sports and esports markets only.<br>**Default**: <code>None</code> |
| <code>wallet</code> | <code>list&#91;str&#93; \| None</code> | Scope to one wallet or a book of wallets (repeatable, up to 25 per request; comma-separated values inside one occurrence also work). Each value is a wallet address, a known username, or a trd_-prefixed trader id, resolved like /api/v1/trader/{address}. The response keeps the board's order and cursor, so pages of a book interleave wallets by current_value_usd. An address this API has never tracked returns its mirror rows or an empty list; a username or trader id that resolves to nothing is a 404 naming wallet; more than 25 values is a 400. min_size defaults to 0 when wallet is present.<br>**Default**: <code>None</code> |
| <code>wallet_query</code> | <code>list&#91;str&#93; \| None</code> | Backward-compatible bracket alias for wallet. Repeatable; same values and limits.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Minimum trader grade allowlist. `A` matches S and A; `B` matches S, A, B; etc.<br>**Default**: <code>None</code> |
| <code>side</code> | <code>[SideListPositionsOrStr](xinsider_com0/models/enums/side_list_positions.py) \| None</code> | Filter by the binary outcome side. `yes` maps to outcome_index=0, `no` to outcome_index=1.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1PositionsResponse](xinsider_com0/models/api_v1_positions_response.py), [ListPositionsErrorBody](xinsider_com0/errors/list_positions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1PositionsResponse](xinsider_com0/models/api_v1_positions_response.py)</code> -- Page of positions

**On `Failure`**: `error` is <code>[ListPositionsErrorBody](xinsider_com0/errors/list_positions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Reports

> Source: [Reports](xinsider_com0/apis/reports.py)

<details>
<summary><code>def get_daily_report_snapshot(date: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ReportsDailyResponse, GetDailyReportSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a dated daily whale-activity report snapshot with source_range, snapshot.status, completeness, and reconciliation metadata. Report whale volume is local whale-alert activity volume, not provider lifetime trader volume.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reports.with_raw_response.get_daily_report_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsDailyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDailyReportSnapshotErrorBody
```

**Async**

```python
result = await async_client.reports.with_raw_response.get_daily_report_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsDailyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDailyReportSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>date</code> | <code>str</code> | UTC report date in YYYY-MM-DD format, from 2024-03-01 (the first day report data covers) through tomorrow UTC. Any other date returns 400 bad_request with error.param=date. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1ReportsDailyResponse](xinsider_com0/models/api_v1_reports_daily_response.py), [GetDailyReportSnapshotErrorBody](xinsider_com0/errors/get_daily_report_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ReportsDailyResponse](xinsider_com0/models/api_v1_reports_daily_response.py)</code> -- Daily report snapshot

**On `Failure`**: `error` is <code>[GetDailyReportSnapshotErrorBody](xinsider_com0/errors/get_daily_report_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_monthly_report_snapshot(month: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ReportsMonthlyResponse, GetMonthlyReportSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a UTC monthly whale-activity report snapshot with source_range, completeness, and reconciliation metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reports.with_raw_response.get_monthly_report_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsMonthlyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonthlyReportSnapshotErrorBody
```

**Async**

```python
result = await async_client.reports.with_raw_response.get_monthly_report_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsMonthlyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMonthlyReportSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>month</code> | <code>str</code> | UTC report month in YYYY-MM format. A month that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400 bad_request with error.param=month. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1ReportsMonthlyResponse](xinsider_com0/models/api_v1_reports_monthly_response.py), [GetMonthlyReportSnapshotErrorBody](xinsider_com0/errors/get_monthly_report_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ReportsMonthlyResponse](xinsider_com0/models/api_v1_reports_monthly_response.py)</code> -- Monthly report snapshot

**On `Failure`**: `error` is <code>[GetMonthlyReportSnapshotErrorBody](xinsider_com0/errors/get_monthly_report_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_reports(granularity: GranularityOrStr, period: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ReportsResponse, GetReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unified convenience route (#4975) that consolidates the three singular report routes. Dispatches to the exact per-granularity cap (daily 50, weekly 100, monthly 200) and date window the legacy /api/v1/reports/{daily,weekly,monthly} routes use, so the response body is byte-identical to the matching legacy route for the same period. An ISO weekly period is a durable canonical snapshot; an explicit weekly from,to pair is an exact ephemeral range limited to 31 inclusive UTC days and never creates a persisted snapshot identity. A wider explicit range returns 400 invalid_query. The three legacy routes stay live. Also reachable via the MCP get_report selector.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reports.with_raw_response.get_reports(Granularity.DAILY, "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReportsErrorBody
```

**Async**

```python
result = await async_client.reports.with_raw_response.get_reports(Granularity.DAILY, "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>granularity</code> | <code>[GranularityOrStr](xinsider_com0/models/enums/granularity.py)</code> | Report granularity selector. |
| <code>period</code> | <code>str</code> | Period token for the granularity. daily: UTC date YYYY-MM-DD. weekly: ISO week YYYY-WW for a durable canonical snapshot, or a from,to YYYY-MM-DD pair for an exact ephemeral range limited to 31 inclusive UTC days. A wider explicit range returns 400 invalid_query. monthly: UTC month YYYY-MM. A period that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400 bad_request with error.param=period. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1ReportsResponse](xinsider_com0/models/api_v1_reports_response.py), [GetReportsErrorBody](xinsider_com0/errors/get_reports_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ReportsResponse](xinsider_com0/models/api_v1_reports_response.py)</code> -- Daily report snapshot

**On `Failure`**: `error` is <code>[GetReportsErrorBody](xinsider_com0/errors/get_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_weekly_report_snapshot(*, from_: str | None = None, to: str | None = None, week: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1ReportsWeeklyResponse, GetWeeklyReportSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a weekly whale-activity report snapshot. Pass an ISO YYYY-WW token for a durable canonical snapshot, or an exact from/to UTC range of at most 31 inclusive days for an ephemeral response. The response identifies closed ranges as final and current ranges as rolling.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reports.with_raw_response.get_weekly_report_snapshot()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsWeeklyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWeeklyReportSnapshotErrorBody
```

**Async**

```python
result = await async_client.reports.with_raw_response.get_weekly_report_snapshot()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1ReportsWeeklyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWeeklyReportSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>from_</code> | <code>str \| None</code> | UTC source-range start in YYYY-MM-DD format; required with to. Together with to, selects an exact ephemeral range of at most 31 inclusive UTC days. A start after tomorrow UTC returns 400 bad_request with error.param=from.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>str \| None</code> | UTC source-range end in YYYY-MM-DD format; required with from. Together with from, selects an exact ephemeral range of at most 31 inclusive UTC days. An end before 2024-03-01, the first day report data covers, returns 400 bad_request with error.param=to.<br>**Default**: <code>None</code> |
| <code>week</code> | <code>str \| None</code> | ISO week selector in YYYY-WW format; alternative to from/to. Selects a durable canonical snapshot. A week that ends before 2024-03-01, the first day report data covers, or starts after tomorrow UTC returns 400 bad_request with error.param=week.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1ReportsWeeklyResponse](xinsider_com0/models/api_v1_reports_weekly_response.py), [GetWeeklyReportSnapshotErrorBody](xinsider_com0/errors/get_weekly_report_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1ReportsWeeklyResponse](xinsider_com0/models/api_v1_reports_weekly_response.py)</code> -- Weekly report snapshot

**On `Failure`**: `error` is <code>[GetWeeklyReportSnapshotErrorBody](xinsider_com0/errors/get_weekly_report_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Streaming

> Source: [Streaming](xinsider_com0/apis/streaming.py)

<details>
<summary><code>def get_stream(*, last_event_id_query: str | None = None, seq: str | None = None, event: str | None = None, condition_id: str | None = None, min_grade: MinGradeOrStr | None = None, wallet: str | None = None, min_size: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, last_event_id: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EventStream[str], GetStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Server-Sent Events stream of the live feed envelopes the platform already broadcasts (whale-trade pulses and other public/Pro feed events). Forwards the same backend-owned envelope shape as the internal feed; no provider data is recomputed. LiveScoreChanged frames may include optional live_score.tennis_points from API-Tennis in scoreboard order. This group has independent source_revision, observed_at, expires_at, set_number, and games; serving_side is omitted when unknown. Discard the group at expiry or set/game mismatch, and never compare its revision with the enclosing Polymarket score revision. Use event=LiveScoreChanged without market, wallet, grade, or size filters to receive these frames, which carry event_slug rather than condition_id. Authenticated via the oxi_sk Bearer key like every other /api/v1 endpoint, and limited to a small number of concurrent connections per API key and a cluster-wide ceiling across all keys (HTTP 429 with Retry-After when either cap is exceeded; HTTP 503 with Retry-After if a required Redis service is briefly unavailable). Each delivered frame carries an SSE id from one cluster-shared sequence that remains valid across backend replicas and process restarts. Reconnect with the Last-Event-ID header (or the last_event_id / seq query fallback) to replay the missed window before resuming live. When the requested resume point is older than the retained window, ahead of the current sequence, separated from live delivery by an uncovered gap, or the server's sequence counter restarts mid-stream (a completeness.status of truncated, lagged, or reset), the stream emits a resync marker event (event: resync) instead of silently skipping frames. Idle connections receive periodic ': keep-alive' comment lines. This is a long-lived response: keep the connection open and read frames as they arrive. Authorization is re-checked for as long as the stream is open: checks become due every 30 seconds and the credential cache has a 10-second TTL. Body polling and lookup I/O can delay terminal delivery. A key that is revoked, expired or rotated, or an account that is deleted, locked or no longer subscribed, ends the stream with one terminal 'event: error' frame and then closes the connection. The frame's JSON is { type: 'error', error: , retry: }; retry is false for every credential and account refusal (a reconnect is refused with the same 401, 402, 403 or 423), and true only when the credential store stopped answering (code rate_limit_unavailable with reason database_unavailable when protected-delivery grace expires 90 seconds after the last confirmed check; terminal arrival depends on body polling), in which case reconnect after the error's retry_at with Last-Event-ID set to the frame's id to resume. Replay uses the same ongoing authorization as live delivery. When a paused response resumes, due authorization and terminal controls run before another protected replay frame is emitted; bytes already handed to HTTP cannot be recalled. A healthy response paused beyond the grace period must complete one fresh check before protected delivery resumes. Compatible unexpired tennis_points survives temporary supplemental snapshot unavailability or contention; expiry and set/game mismatch still clear it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.streaming.with_raw_response.get_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EventStream[str]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamErrorBody
```

**Async**

```python
result = await async_client.streaming.with_raw_response.get_stream()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AsyncEventStream[str]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>last_event_id_query</code> | <code>str \| None</code> | Query-string fallback for the Last-Event-ID resume cursor when the client cannot set the request header. Numeric cluster-shared sequence id; non-numeric or absent attaches live with no replay. A future or expired id emits resync.<br>**Default**: <code>None</code> |
| <code>seq</code> | <code>str \| None</code> | Alias for last_event_id. Numeric cluster-shared sequence id to resume after; non-numeric or absent attaches live with no replay. A future or expired id emits resync.<br>**Default**: <code>None</code> |
| <code>event</code> | <code>str \| None</code> | Optional per-connection subscribe-time filter. Comma-separated list of frame wire types (the SSE 'type' discriminator, e.g. WhaleTradesInserted,wallet_grade_changed); a frame passes only when its type is in the set. An unknown token returns HTTP 400 naming the offending value. An empty/all-whitespace value is treated as absent (no constraint). Applied to BOTH the replay window and live frames, and always AFTER the per-subscriber privacy gate, so it can never widen visibility beyond what the key may already see. Combines with condition_id and min_grade as a logical AND; an absent param adds no constraint.<br>**Default**: <code>None</code> |
| <code>condition_id</code> | <code>str \| None</code> | Optional per-connection subscribe-time filter. Raw provider condition_id or mkt_-prefixed market id (normalized the same way the other v1 market endpoints normalize). A frame passes only when it carries a matching condition_id field; frames that carry no condition_id (e.g. whale-pulse events) are EXCLUDED while this is set. An empty value after normalization returns HTTP 400. Combines with event and min_grade as a logical AND; an absent param adds no constraint.<br>**Default**: <code>None</code> |
| <code>min_grade</code> | <code>[MinGradeOrStr](xinsider_com0/models/enums/min_grade.py) \| None</code> | Optional per-connection subscribe-time filter. A frame passes only when it carries a grade field whose grade is better-or-equal to this minimum (S is best). Frames without a grade (every frame except wallet_grade_changed and LargeTradeInsertedV2) are excluded. An invalid grade returns HTTP 400. Combines with the other filters as a logical AND.<br>**Default**: <code>None</code> |
| <code>wallet</code> | <code>str \| None</code> | Filter LargeTradeInsertedV2 frames to this Polymarket wallet. Other event types have no wallet and are excluded when set. Applied to live and retained Redis frames after privacy checks.<br>**Default**: <code>None</code> |
| <code>min_size</code> | <code>str \| None</code> | Filter LargeTradeInsertedV2 frames to trades at or above this USD notional. Positive decimal with at most six places; other event types are excluded when set.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>last_event_id</code> | <code>str \| None</code> | Cluster-shared sequence id of the last frame the client successfully processed. The stream replays the strictly-newer retained window before resuming live, even when reconnect routing changes replicas. A future or expired id emits resync. Browser EventSource clients send this automatically on reconnect. Omit to attach live from now.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;EventStream&#91;str&#93;, [GetStreamErrorBody](xinsider_com0/errors/get_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>EventStream&#91;str&#93;</code>, its body not yet read -- Open Server-Sent Events stream. The body is an unbounded text/event-stream of frames; each data frame is a JSON feed envelope (with cluster-shared seq, published_at, type, and event-specific fields) and carries an SSE id equal to seq. resync marker frames use event: resync for expired, future, lagged, sequence-reset, or otherwise uncovered cursors. A terminal event: error frame (id: <last observed seq>, data: { type: 'error', error: { code, message, ... }, retry: <boolean> }) ends the stream when the key or account it was opened with no longer authorizes it, or when the credential store has not confirmed it within 90 seconds; the connection closes after it.

**On `Failure`**: `error` is <code>[GetStreamErrorBody](xinsider_com0/errors/get_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SuspiciousTrades

> Source: [SuspiciousTrades](xinsider_com0/apis/suspicious_trades.py)

<details>
<summary><code>def get_suspicious_trade(id_: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1SuspiciousTradesResponseGetSuspiciousTrade, GetSuspiciousTradeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one suspicious trade by raw whale_alerts.id or the rf_-prefixed id emitted by list responses. A flag on a market outside sports and esports returns 404 not_found with error.reason=market_out_of_scope (#27305); stop requesting it. Canonical since 2026-09-23; GET /api/v1/insider-radar/{id} is its deprecated alias and keeps answering object: radar_flag.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suspicious_trades.with_raw_response.get_suspicious_trade("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SuspiciousTradesResponseGetSuspiciousTrade
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSuspiciousTradeErrorBody
```

**Async**

```python
result = await async_client.suspicious_trades.with_raw_response.get_suspicious_trade("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SuspiciousTradesResponseGetSuspiciousTrade
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSuspiciousTradeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Raw whale_alerts.id or rf_-prefixed suspicious trade id. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1SuspiciousTradesResponseGetSuspiciousTrade](xinsider_com0/models/api_v1_suspicious_trades_response_get_suspicious_trade.py), [GetSuspiciousTradeErrorBody](xinsider_com0/errors/get_suspicious_trade_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1SuspiciousTradesResponseGetSuspiciousTrade](xinsider_com0/models/api_v1_suspicious_trades_response_get_suspicious_trade.py)</code> -- Suspicious trade

**On `Failure`**: `error` is <code>[GetSuspiciousTradeErrorBody](xinsider_com0/errors/get_suspicious_trade_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_suspicious_trades(*, limit: int | None = 20, cursor: str | None = None, min_suspicion: float | None = 0.0, severity: SeverityOrStr | None = None, mode: ModeOrStr | None = Mode.LIVE, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1SuspiciousTradesResponse, ListSuspiciousTradesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stored trades whose recorded suspicion score meets the live flag threshold. Evidence contains the scorer's stored signals. Cursor-paginated by suspicion score. mode=live (default) uses fresh cached pages; mode=stable pins pagination to one published scoring generation and returns cursor_expired when scores or filters change. Sports and esports markets only (#27305): a flag on a market outside product scope is not listed, and the detail route answers it 404 not_found with error.reason=market_out_of_scope. Canonical since 2026-09-23; GET /api/v1/insider-radar is its deprecated alias.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.suspicious_trades.with_raw_response.list_suspicious_trades()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SuspiciousTradesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSuspiciousTradesErrorBody
```

**Async**

```python
result = await async_client.suspicious_trades.with_raw_response.list_suspicious_trades()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1SuspiciousTradesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSuspiciousTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>limit</code> | <code>int \| None</code> | Maximum number of suspicious trades to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response.<br>**Default**: <code>None</code> |
| <code>min_suspicion</code> | <code>float \| None</code> | Minimum suspicion score (0-100). The live flag floor of 60 also applies.<br>**Default**: <code>0.0</code> |
| <code>severity</code> | <code>[SeverityOrStr](xinsider_com0/models/enums/severity.py) \| None</code> | Compatible filter. flag selects live threshold crossings. watch returns no rows because no live watch policy exists.<br>**Default**: <code>None</code> |
| <code>mode</code> | <code>[ModeOrStr](xinsider_com0/models/enums/mode.py) \| None</code> | Pagination mode. live (default) keeps the 120-second response cache; stable pins the walk to one published scoring generation and binds the cursor to the limit and filters.<br>**Default**: <code>Mode.LIVE</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1SuspiciousTradesResponse](xinsider_com0/models/api_v1_suspicious_trades_response.py), [ListSuspiciousTradesErrorBody](xinsider_com0/errors/list_suspicious_trades_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1SuspiciousTradesResponse](xinsider_com0/models/api_v1_suspicious_trades_response.py)</code> -- Suspicious trades list

**On `Failure`**: `error` is <code>[ListSuspiciousTradesErrorBody](xinsider_com0/errors/list_suspicious_trades_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## System

> Source: [System](xinsider_com0/apis/system.py)

<details>
<summary><code>def get_api_discovery(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1Response, GetApiDiscoveryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unauthenticated API-origin discovery document pointing agents to the canonical API base URL, full docs, web-origin OpenAPI spec, health check, and the COMPLETE index of authenticated data routes. data.authenticated_routes is the whole authenticated route surface, not a sample: it carries every authenticated route this spec documents, so an agent that starts here never has to guess a path. The index is a hand-maintained const in backend/src/api_v1/discovery.rs kept in step with this spec by review; no automated check compares the two, so treat this spec as authoritative if they ever disagree.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system.with_raw_response.get_api_discovery()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiDiscoveryErrorBody
```

**Async**

```python
result = await async_client.system.with_raw_response.get_api_discovery()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1Response
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetApiDiscoveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1Response](xinsider_com0/models/api_v1_response.py), [GetApiDiscoveryErrorBody](xinsider_com0/errors/get_api_discovery_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1Response](xinsider_com0/models/api_v1_response.py)</code> -- API discovery document

**On `Failure`**: `error` is <code>[GetApiDiscoveryErrorBody](xinsider_com0/errors/get_api_discovery_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_coverage(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1CoverageResponse, GetCoverageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unauthenticated discovery endpoint that declares which V1 data surfaces the API serves for Polymarket, the one venue it covers. Every capability reports supported. Coverage is sports and esports markets only (#27299): a market outside them answers 404 not_found with error.reason market_out_of_scope, and a category filter outside them answers 400 bad_request with param category on the reads that filter by it: large trades and their history, large positions, the leaderboard, market search and explore, and sharp-money flows. GET /api/v1/positions and GET /api/v1/trader/{address}/categories do not refuse a category value (#27581). Canonical since #16315; GET /api/v1/platforms is its deprecated alias with the same body.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system.with_raw_response.get_coverage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoverageErrorBody
```

**Async**

```python
result = await async_client.system.with_raw_response.get_coverage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1CoverageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1CoverageResponse](xinsider_com0/models/api_v1_coverage_response.py), [GetCoverageErrorBody](xinsider_com0/errors/get_coverage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1CoverageResponse](xinsider_com0/models/api_v1_coverage_response.py)</code> -- Polymarket coverage

**On `Failure`**: `error` is <code>[GetCoverageErrorBody](xinsider_com0/errors/get_coverage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_health(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1HealthResponse, GetHealthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns API health status. No authentication required. Limited to 120 requests per minute per IP.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system.with_raw_response.get_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHealthErrorBody
```

**Async**

```python
result = await async_client.system.with_raw_response.get_health()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1HealthResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHealthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1HealthResponse](xinsider_com0/models/api_v1_health_response.py), [GetHealthErrorBody](xinsider_com0/errors/get_health_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1HealthResponse](xinsider_com0/models/api_v1_health_response.py)</code> -- Health status

**On `Failure`**: `error` is <code>[GetHealthErrorBody](xinsider_com0/errors/get_health_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_platforms(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1PlatformsResponse, GetPlatformsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deprecated since #16315: use GET /api/v1/coverage, which serves the same body. This path stays live until its sunset on 2027-02-01 (#29351) and answers with Deprecation, Sunset and successor Link headers; from that date it answers 410 Gone with error.code endpoint_retired. Unauthenticated discovery endpoint that declares which V1 data surfaces the API serves for Polymarket, the one venue it covers. Every capability reports supported. Coverage is sports and esports markets only (#27299): a market outside them answers 404 not_found with error.reason market_out_of_scope, and a category filter outside them answers 400 bad_request with param category on the reads that filter by it: large trades and their history, large positions, the leaderboard, market search and explore, and sharp-money flows. GET /api/v1/positions and GET /api/v1/trader/{address}/categories do not refuse a category value (#27581).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system.with_raw_response.get_platforms()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PlatformsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlatformsErrorBody
```

**Async**

```python
result = await async_client.system.with_raw_response.get_platforms()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1PlatformsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPlatformsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1PlatformsResponse](xinsider_com0/models/api_v1_platforms_response.py), [GetPlatformsErrorBody](xinsider_com0/errors/get_platforms_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1PlatformsResponse](xinsider_com0/models/api_v1_platforms_response.py)</code> -- Platform capability matrix

**On `Failure`**: `error` is <code>[GetPlatformsErrorBody](xinsider_com0/errors/get_platforms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def redirect_api_openapi_spec(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RedirectApiOpenapiSpecErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unauthenticated API-origin compatibility redirect to the canonical web-origin OpenAPI JSON document at https://0xinsider.com/api/v1/openapi.json.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.system.with_raw_response.redirect_api_openapi_spec()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RedirectApiOpenapiSpecErrorBody
```

**Async**

```python
result = await async_client.system.with_raw_response.redirect_api_openapi_spec()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RedirectApiOpenapiSpecErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [RedirectApiOpenapiSpecErrorBody](xinsider_com0/errors/redirect_api_openapi_spec_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RedirectApiOpenapiSpecErrorBody](xinsider_com0/errors/redirect_api_openapi_spec_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 408, 429, 500 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Traders

> Source: [Traders](xinsider_com0/apis/traders.py)

<details>
<summary><code>def batch_get_traders(body: ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TradersBatchResponse, BatchGetTradersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns traders for 1-25 wallet addresses or known usernames. Results preserve request order, duplicate inputs return duplicate rows, and each item is charged one batch item unit before execution. A wallet address this API does not track yet returns data with sync_status "unknown", matching the single trader endpoint. A username, trd_ id or numeric trader id that resolves to no trader is a per-item not_found error with error.param "traders", never an ok row keyed on the input.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.batch_get_traders(
    ApiV1TradersBatchRequest(
        traders=["swisstony", "0x0000000000000000000000000000000000000000"], expand=[ExpandVariantKiupkc.STRATEGY]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TradersBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetTradersErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.batch_get_traders(
    ApiV1TradersBatchRequest(
        traders=["swisstony", "0x0000000000000000000000000000000000000000"], expand=[ExpandVariantKiupkc.STRATEGY]
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TradersBatchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetTradersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1TradersBatchRequest](xinsider_com0/models/api_v1_traders_batch_request.py) \| [ApiV1TradersBatchRequestDict](xinsider_com0/models/api_v1_traders_batch_request.py)</code> | Batch trader lookup request. Supply 1-25 wallet addresses, usernames, trd_-prefixed IDs, or integer trader IDs. Optional expand flags apply to every item. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TradersBatchResponse](xinsider_com0/models/api_v1_traders_batch_response.py), [BatchGetTradersErrorBody](xinsider_com0/errors/batch_get_traders_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TradersBatchResponse](xinsider_com0/models/api_v1_traders_batch_response.py)</code> -- Ordered batch trader results

**On `Failure`**: `error` is <code>[BatchGetTradersErrorBody](xinsider_com0/errors/batch_get_traders_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 413, 415, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_trader_export(address: str, job_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TraderExportJob, CancelTraderExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a submitted export and returns the job resource, the same shape the status route returns. A queued job reads cancelled at once and no worker will start it. A running job reads cancel_requested until the worker reaches its next safe point, then cancelled: the worker checks every 5 seconds while it reads the snapshot and between upload parts, and once more at the last point before the file is published; a storage request already in flight finishes first (each is bounded at 120 seconds), and a partial upload is discarded. If the worker itself stops first, the job reads cancelled as that worker shuts down for a deploy, and otherwise within a minute of its 30-minute lease lapsing. A job a cancel can no longer reach is returned unchanged with 200: once its upload is being completed it finishes as ready (or reconcile_required, then ready or failed), and ready, failed, expired and cancelled jobs are terminal. A cancel never deletes a ready file; compare status before and after. Repeating the request is safe: it converges on the same state and never repeats a transition, so a client that lost the answer can send it again or read the status route. While terminal is false, poll the status route after poll_after_s. Quota is unchanged: the submit's reservation keeps counting toward the per-user daily and per-address hourly export caps for its full window, as a failed export's does, and a job its owner asked to cancel is never reused by a later submit, which reserves a new job. Webhook endpoints subscribed to export_job_cancelled receive it when the job reaches cancelled. An unknown job id, or a job owned by another account or submitted for another trader, answers 404 exactly as the status route does.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.cancel_trader_export("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TraderExportJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelTraderExportErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.cancel_trader_export("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TraderExportJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelTraderExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID emitted by this API. |
| <code>job_id</code> | <code>int</code> | Export job id returned by the submit route. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[TraderExportJob](xinsider_com0/models/trader_export_job.py), [CancelTraderExportErrorBody](xinsider_com0/errors/cancel_trader_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TraderExportJob](xinsider_com0/models/trader_export_job.py)</code> -- The job after the cancel: cancelled, cancel_requested, or unchanged when a cancel can no longer reach it.

**On `Failure`**: `error` is <code>[CancelTraderExportErrorBody](xinsider_com0/errors/cancel_trader_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_whale_dataset(job_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WhaleDatasetJob, CancelWhaleDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancel queued jobs immediately and request running jobs stop at their next safe point. Repeating cancel converges on the current state; cancellation after the completion fence leaves the artifact ready. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.cancel_whale_dataset(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WhaleDatasetJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelWhaleDatasetErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.cancel_whale_dataset(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WhaleDatasetJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelWhaleDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>int</code> | Dataset job ID returned by submit; another owner or a trader export returns 404. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[WhaleDatasetJob](xinsider_com0/models/whale_dataset_job.py), [CancelWhaleDatasetErrorBody](xinsider_com0/errors/cancel_whale_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WhaleDatasetJob](xinsider_com0/models/whale_dataset_job.py)</code> -- Owner-scoped dataset lifecycle and immutable manifest when ready.

**On `Failure`**: `error` is <code>[CancelWhaleDatasetErrorBody](xinsider_com0/errors/cancel_whale_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def download_trader_export(address: str, job_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DownloadTraderExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Redirects (302) to a presigned URL lasting at most one hour and no later than the job's expires_at for the finished export file while the job status is 'ready' and expires_at has not passed. The file is gzip-compressed and served with the format's Content-Type (application/json, application/x-ndjson, or text/csv). Returns 400 while the job is queued, running, cancel_requested or reconciling (poll the status route first) and for a failed or cancelled job (submit a new export); returns 410 with error.code not_found and error.reason export_expired once the retention window has passed, less than one whole second remains when signing, or the file has been retired, so the redirect never points at a file that is gone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.download_trader_export("some example string", 1)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadTraderExportErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.download_trader_export("some example string", 1)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadTraderExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID emitted by this API. |
| <code>job_id</code> | <code>int</code> | Export job id returned by the submit route. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [DownloadTraderExportErrorBody](xinsider_com0/errors/download_trader_export_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DownloadTraderExportErrorBody](xinsider_com0/errors/download_trader_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 410, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def download_whale_dataset(job_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DownloadWhaleDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download only a ready artifact; status handles failure and cancellation. Retired artifacts return 410 at serving time. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.download_whale_dataset(1)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadWhaleDatasetErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.download_whale_dataset(1)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DownloadWhaleDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>int</code> | Dataset job ID returned by submit; another owner or a trader export returns 404. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;None, [DownloadWhaleDatasetErrorBody](xinsider_com0/errors/download_whale_dataset_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DownloadWhaleDatasetErrorBody](xinsider_com0/errors/download_whale_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 410, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_position_timeline(address: str, condition_id: str, *, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderPositionTimelineResponse, GetPositionTimelineErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns stored Polymarket fills for one tracked trader in one market, newest first, with outcome-specific running_amount and running_avg_price including earlier stored fills before pagination. Stored fills start 2026-07-17; the timeline returns no fill before that date. The {address} segment accepts the same identity shapes as the plural alias: wallet, username, trd_-prefixed trader id, bare integer traders.id, or @username, resolved with precedence @username -> wallet -> trd_ -> integer -> username. A leading @ resolves the rest as a username only, which is how to reach an all-digit username that the integer rule reads as an id. Only warm-tier traders, the wallets we sync most often, are served; others return 404. The cumulative buy-weighted fill average is unchanged by sells. Split, merge, redemption and neg-risk activity are excluded; totals are not complete holdings or provider current-position avgPrice. Cursor-paginated; values stay stable across page sizes/cursors for unchanged source history.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_position_timeline("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderPositionTimelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPositionTimelineErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_position_timeline(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderPositionTimelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPositionTimelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id, or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @ forces a username lookup, for all-digit usernames); wallet matching is case-insensitive. |
| <code>condition_id</code> | <code>str</code> | Market condition_id. One timeline per (trader, market). |
| <code>limit</code> | <code>int \| None</code> | Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderPositionTimelineResponse](xinsider_com0/models/api_v1_trader_position_timeline_response.py), [GetPositionTimelineErrorBody](xinsider_com0/errors/get_position_timeline_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderPositionTimelineResponse](xinsider_com0/models/api_v1_trader_position_timeline_response.py)</code> -- Position timeline page

**On `Failure`**: `error` is <code>[GetPositionTimelineErrorBody](xinsider_com0/errors/get_position_timeline_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_position_timeline_by_id(trader: str, condition_id: str, *, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TradersPositionTimelineResponse, GetPositionTimelineByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unified trader-timeline route (#4975). {trader} accepts all five identity shapes - 0x... wallet, username, trd_-prefixed trader id, bare integer id, and @username (a username lookup only, for all-digit usernames) - resolved by the single shared trader-identity resolver. Returns stored Polymarket fills for one tracked trader in one market, newest first, with server-computed running_amount and running_avg_price. Stored fills start 2026-07-17; the timeline returns no fill before that date. Only warm-tier traders, the wallets we sync most often, are tracked; other traders return 404. Response payload matches the singular GET /api/v1/trader/{address}/position-timeline route for the same (trader, market), except for the per-request meta.request_id. The prior integer-id-only variant is preserved: the same path now accepts every identity shape.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_position_timeline_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TradersPositionTimelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPositionTimelineByIdErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_position_timeline_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TradersPositionTimelineResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPositionTimelineByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>trader</code> | <code>str</code> | Trader identity: 0x... wallet address, username, trd_-prefixed trader id, bare integer traders.id, or @username. Resolved with precedence @username -> wallet -> trd_ -> integer -> username (a leading @ forces a username lookup, for all-digit usernames). Unknown identities return 404. |
| <code>condition_id</code> | <code>str</code> | Market condition_id. One timeline per (trader, market). |
| <code>limit</code> | <code>int \| None</code> | Maximum number of timeline events to return. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor from previous response's next_cursor.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TradersPositionTimelineResponse](xinsider_com0/models/api_v1_traders_position_timeline_response.py), [GetPositionTimelineByIdErrorBody](xinsider_com0/errors/get_position_timeline_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TradersPositionTimelineResponse](xinsider_com0/models/api_v1_traders_position_timeline_response.py)</code> -- Position timeline page

**On `Failure`**: `error` is <code>[GetPositionTimelineByIdErrorBody](xinsider_com0/errors/get_position_timeline_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader(address: str, *, expand: list[Expand0XinsiderComTradersApiOrStr] | None = None, expand_query: list[ExpandVariantKiupkcOrStr] | None = None, max_age_s: int | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderResponse, GetTraderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a trader's grade (S through F), P&L, win rate, and optional strategy/category data. The path accepts either an Ethereum wallet address, a known trader username, or a trd_-prefixed trader ID emitted by this API. A wallet address this API does not track yet returns 200 with sync_status "unknown" instead of 404, so it can be polled. A value that is not a wallet address and matches no username or trader ID this API knows returns 404 not_found with error.param address; it is never echoed back as a trader address. The additive `stats.exact.total_volume` field carries a decimal string with unit, scale and basis metadata; parse it with decimal-safe arithmetic and keep the numeric twin for display. P&L and stats cover sports and esports markets only (#29830): `pnl.in_scope` (#27311) is the wallet's sports and esports record, the P&L the 0xinsider profile headlines, and `stats` counts the same markets. The wallet-wide `pnl.total`, `pnl.net_total`, `pnl.realized`, `pnl.exact`, `pnl.correction` and `stats.daily_win_rate` are deprecated and never sent since 2026-10-27; `pnl.unrealized` stays wallet-wide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this API. |
| <code>expand</code> | <code>list&#91;[Expand0XinsiderComTradersApiOrStr](xinsider_com0/models/enums/expand0_xinsider_com_traders_api.py)&#93; \| None</code> | Backward-compatible alias for expand. Repeatable: strategy, categories, trust. quant_metrics is accepted and returns nothing since 2026-10-27.<br>**Default**: <code>None</code> |
| <code>expand_query</code> | <code>list&#91;[ExpandVariantKiupkcOrStr](xinsider_com0/models/enums/expand_variant_kiupkc.py)&#93; \| None</code> | Include heavy fields and trust metadata. Repeatable: strategy, categories, trust. quant_metrics is accepted and returns nothing since 2026-10-27.<br>**Default**: <code>None</code> |
| <code>max_age_s</code> | <code>int \| None</code> | Opt into a whole-response freshness ceiling in seconds. The server returns 200 only when data_quality.status is fresh and data_quality.as_of is no older than this value; otherwise it returns 409 with error.reason=freshness_ceiling_unsatisfied. No refresh or alternate read is attempted.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderResponse](xinsider_com0/models/api_v1_trader_response.py), [GetTraderErrorBody](xinsider_com0/errors/get_trader_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderResponse](xinsider_com0/models/api_v1_trader_response.py)</code> -- Trader profile

**On `Failure`**: `error` is <code>[GetTraderErrorBody](xinsider_com0/errors/get_trader_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_category_records(address: str, *, category: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderCategoriesResponse, GetTraderCategoryRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one wallet's win record in every canonical category it has a settled market in: wins, decided (wins plus losses) and the rate, per category, busiest category first. These are the same counts the Pick of the Day holder chips carry. The Esports record also carries games: the wallet's record in each esports title it has a settled market in (LoL, CS2, Dota 2, Valorant, ...), the same per-game record the holder chips and GET /api/v1/market/{condition_id}/holders name in category_win_rate_game, with the same counts, floor and status rule; the Esports row itself stays the whole bucket, which is what a chip falls back to when a game record is thin. The basis is every settled market at any position size, which is NOT the basis of category_strengths on GET /api/v1/trader/{address}?expand=categories: that breakdown keeps the 20 USD notional floor and the entry-price rule its ranks depend on, so the two legitimately differ, in both directions. Measured on production 2026-09-22 over the 122,497 wallet-category pairs with at least 20 decided markets on both bases: the floored rate was higher in 56.5% of pairs, lower in 34.5% and equal in 9.0%, median +0.6 points, p10 -4.6, p90 +9.8, and 14.0% of pairs differ by 10 points or more. Neither rate corrects the other. The difference is not only small positions: on a 1-in-250 wallet sample the same day, admitted markets won 56.6% while markets dropped by the notional floor alone won 45.2% and markets dropped by the entry-price rule alone won 48.7%. The two tables also run on different clocks, this one rebuilt daily and that breakdown updated incrementally, so a same-day read can differ on timing alone. A category or game with fewer than min_decided_for_win_rate decided markets keeps its counts and returns win_rate null with status not_enough_data, so a caller can apply its own sample rule. A category the wallet has no settled market in is omitted entirely, and so is a game: an absent entry means no record, never a 0% record. A resolved trader with no settled market returns an empty records array (HTTP 200); an unknown address returns 404. Sports and esports only (#27311): records cover sports and esports categories only, so a wallet whose settled markets are all elsewhere returns an empty records array.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_category_records("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderCategoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderCategoryRecordsErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_category_records("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderCategoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderCategoryRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address (0x...), username, or trd_-prefixed trader id. |
| <code>category</code> | <code>str \| None</code> | Filter to one canonical category, matched through the same rollup every other category surface uses: soccer, EPL and champions league all reach Soccer, every esports label folds into Esports, and football is AMERICAN football and reaches Football. A filter that reaches Esports returns the Esports record with all of its games; a game is not a filter of its own, so ask for esports and read games. A sports or esports category the wallet has no record in answers 200 with an empty records array, never 404. Sports and esports only (#27311): a category outside them, or a value that reaches no category, returns 400 bad_request with param category and names the accepted buckets.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderCategoriesResponse](xinsider_com0/models/api_v1_trader_categories_response.py), [GetTraderCategoryRecordsErrorBody](xinsider_com0/errors/get_trader_category_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderCategoriesResponse](xinsider_com0/models/api_v1_trader_categories_response.py)</code> -- Trader category win records

**On `Failure`**: `error` is <code>[GetTraderCategoryRecordsErrorBody](xinsider_com0/errors/get_trader_category_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_context(address: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderContextResponse, GetTraderContextErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a single structured context object for one trader: the full trader profile (same shape as GET /api/v1/trader/{address}) plus a position_summary (sync coverage and realized/unrealized P&L rollups, with an as_of open-position freshness clock), the data_as_of freshness timestamp (the open-position data's latest /positions snapshot, else last completed sync; the snapshot advances only open positions, so resolved counts and win rate still date to the last full sync; native realized P&L follows its accounting snapshot), and a freshness_note describing the point-in-time snapshot semantics. The path accepts an Ethereum wallet address (0x...), a known trader username, or a trd_-prefixed trader ID emitted by this API. position_summary is omitted when the trader is not in the local database or native net economics is unavailable; realized fields remain numeric when present; a wallet address this API does not track yet returns 200 with sync_status 'unknown' on the nested trader (no 404), while a value that is not a wallet address and matches no username or trader ID this API knows returns 404 not_found with error.param address. Append .md to the path for the Markdown rendering.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_context("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderContextResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderContextErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_context("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderContextResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderContextErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this API. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderContextResponse](xinsider_com0/models/api_v1_trader_context_response.py), [GetTraderContextErrorBody](xinsider_com0/errors/get_trader_context_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderContextResponse](xinsider_com0/models/api_v1_trader_context_response.py)</code> -- Trader context

**On `Failure`**: `error` is <code>[GetTraderContextErrorBody](xinsider_com0/errors/get_trader_context_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_context_markdown(address: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, GetTraderContextMarkdownErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a single human- and LLM-readable Markdown briefing for one trader: identity, grade, P&L, position coverage, and freshness. The path accepts an Ethereum wallet address (0x...), a known trader username, or a trd_-prefixed trader ID emitted by this API. A wallet address this API does not track yet still returns 200 with a degraded 'not yet synced' document (no 404). A value that is not a wallet address and matches no username or trader ID this API knows returns 404 not_found with error.param address, as the JSON error envelope. The Markdown variant does not emit an ETag and does not support conditional requests; use the JSON variant (drop the .md suffix) for ETag/If-None-Match handling.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_context_markdown("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderContextMarkdownErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_context_markdown("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderContextMarkdownErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Ethereum wallet address (0x...), known trader username, or trd_-prefixed trader ID emitted by this API. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;str, [GetTraderContextMarkdownErrorBody](xinsider_com0/errors/get_trader_context_markdown_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Trader context document (Markdown)

**On `Failure`**: `error` is <code>[GetTraderContextMarkdownErrorBody](xinsider_com0/errors/get_trader_context_markdown_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_export_snapshot(address: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderExportResponse, GetTraderExportSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns export source-range, completeness, volume reconciliation, row-count estimate, and large-export policy for one trader. To download the full dataset programmatically, POST to this same path to submit an async export job (json | ndjson | csv), then poll the status route and follow the download route once ready.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_export_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderExportSnapshotErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_export_snapshot("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderExportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderExportSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID emitted by this API. Bare integer database IDs are not accepted. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderExportResponse](xinsider_com0/models/api_v1_trader_export_response.py), [GetTraderExportSnapshotErrorBody](xinsider_com0/errors/get_trader_export_snapshot_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderExportResponse](xinsider_com0/models/api_v1_trader_export_response.py)</code> -- Trader export snapshot metadata

**On `Failure`**: `error` is <code>[GetTraderExportSnapshotErrorBody](xinsider_com0/errors/get_trader_export_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_export_status(address: str, job_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TraderExportJob, GetTraderExportStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the job resource for a submitted export: status (queued | running | cancel_requested | reconcile_required | ready | failed | expired | cancelled), terminal, next_action and poll_after_s, the lifecycle timestamps, the retention window (expires_at) and, once the file is written, data_as_of and the artifact identity. A ready job past expires_at reads expired; a queued, running or reconciling job past expires_at reads failed. Work stops at retention safe points; completion and reconciliation cannot publish ready after expiry. The failure event carries failure_reason expired_before_completion and next_action resubmit; delivery never extends retention. A running job its owner cancelled reads cancel_requested until the worker stops, then cancelled. failed, cancelled and expired jobs stay readable for 48 hours, then 404.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_export_status("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TraderExportJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderExportStatusErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_export_status("some example string", 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TraderExportJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderExportStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID emitted by this API. |
| <code>job_id</code> | <code>int</code> | Export job id returned by the submit route. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[TraderExportJob](xinsider_com0/models/trader_export_job.py), [GetTraderExportStatusErrorBody](xinsider_com0/errors/get_trader_export_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TraderExportJob](xinsider_com0/models/trader_export_job.py)</code> -- Export job state

**On `Failure`**: `error` is <code>[GetTraderExportStatusErrorBody](xinsider_com0/errors/get_trader_export_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_grade_at(address: str, as_of: RFC3339DateTime, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderGradeAtResponse, GetTraderGradeAtErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Reads one trader's recorded grade at as_of from prospective visibility evidence. Before the first recorded observation, after deletion, or during a grade-transition gap, status is unknown and grade is null; a recorded ungraded trader instead has status ungraded. available_from is the first proven observation for this trader, not a claim that earlier grades can be reconstructed. observed_at is when the grade writer began the transition and published_by is the later confirmation that the row was committed, not an exact commit time. Older observations have null model_version, model_build_sha and source_observed_by; do not substitute a current grade or a dated ranking row. The requested event time, publication bounds and model provenance are separate. Use a grade only when status is graded. This is additive; the current-grade trader and leaderboard operations do not change.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_grade_at(
    "some example string", datetime(2026, 9, 21, 12, 0, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderGradeAtResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderGradeAtErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_grade_at(
    "some example string", datetime(2026, 9, 21, 12, 0, 0, tzinfo=timezone.utc)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderGradeAtResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderGradeAtErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address (0x...), username, or trd_-prefixed trader id. |
| <code>as_of</code> | <code>RFC3339DateTime</code> | RFC3339 instant whose historically visible grade is requested. Future instants are refused. Send the trade or decision time, not the ranking date. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>if_none_match</code> | <code>str \| None</code> | Conditional GET validator from a previous ETag. Matching values return 304 Not Modified with an empty body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderGradeAtResponse](xinsider_com0/models/api_v1_trader_grade_at_response.py), [GetTraderGradeAtErrorBody](xinsider_com0/errors/get_trader_grade_at_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderGradeAtResponse](xinsider_com0/models/api_v1_trader_grade_at_response.py)</code> -- Grade visibility at the requested instant, including explicit unknown coverage

**On `Failure`**: `error` is <code>[GetTraderGradeAtErrorBody](xinsider_com0/errors/get_trader_grade_at_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trader_pnl(address: str, *, from_: str | None = None, to: str | None = None, sections: list[SectionOrStr] | None = None, sections_query: list[SectionsOrStr] | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1TraderPnlResponse, GetTraderPnlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a trader's sports and esports daily P&L time series and pre-derived stats: entries (daily realized P&L and its running sum), period stats (all/90d/30d/7d), monthly aggregation, per-year totals, the drawdown series, series_status, and realized, which reconciles the days with the wallet's Sports P&L (pnl.in_scope.realized_pnl on GET /api/v1/trader/{address}): the days plus realized.undated_pnl equal it. A day's daily_change is the realized P&L of the wallet's sports and esports markets dated to that UTC day, the resolution day for a settled market, else the last trade day. series_status pending means the series is not computed yet; its empty sections never mean zero. A resolved trader with no sports or esports day returns an empty structured object (HTTP 200), as does a wallet that traded no sports or esports market (series_status ready, realized null, freshness_at its last completed sync; since 2026-10-29, #30589, #30657) or that trades only combos and holds no single sports or esports market (the same; since 2026-10-29, #30637); an unknown address returns 404. Optional from/to and sections bound what comes back: from/to clip the two daily series (entries, drawdown) to an inclusive UTC date window, and sections names which of the five sections the body carries. A request that sends none of the three receives the whole object and no data.view. A body built with any of them carries data.view, which names the bounds, the sections applied, the size of the full series and the last daily point before the window; a section the request excluded is absent from data, not null or empty. stats, monthly and year_totals keep their full-period definitions whatever the window says, so an economic value never changes meaning because a chart asked for seven days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_trader_pnl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderPnlResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderPnlErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_trader_pnl("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1TraderPnlResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTraderPnlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address (0x...), username, or trd_-prefixed trader id. |
| <code>from_</code> | <code>str \| None</code> | Inclusive UTC calendar-date lower bound in YYYY-MM-DD form for the daily series (entries and drawdown). Omit for the whole stored history. A value that is not a calendar date, or a from later than to, returns 400 bad_request with error.param from. Does not change stats, monthly or year_totals, which stay defined over the full history.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>str \| None</code> | Inclusive UTC calendar-date upper bound in YYYY-MM-DD form for the daily series (entries and drawdown). Omit for the whole stored history. A value that is not a calendar date returns 400 bad_request with error.param to. Does not change stats, monthly or year_totals.<br>**Default**: <code>None</code> |
| <code>sections</code> | <code>list&#91;[SectionOrStr](xinsider_com0/models/enums/section.py)&#93; \| None</code> | Which sections of the object to return. Repeatable and comma-separated: entries, stats, monthly, year_totals, drawdown. Omit it, or send it empty, for all five. A section left out is absent from data. An unrecognized name returns 400 bad_request with error.param sections rather than being ignored, so a typo cannot look like a successful request that silently dropped the section you came for.<br>**Default**: <code>None</code> |
| <code>sections_query</code> | <code>list&#91;[SectionsOrStr](xinsider_com0/models/enums/sections.py)&#93; \| None</code> | Backward-compatible bracket alias for sections, for clients that emit array keys. Repeatable and comma-separated: entries, stats, monthly, year_totals, drawdown.<br>**Default**: <code>None</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1TraderPnlResponse](xinsider_com0/models/api_v1_trader_pnl_response.py), [GetTraderPnlErrorBody](xinsider_com0/errors/get_trader_pnl_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1TraderPnlResponse](xinsider_com0/models/api_v1_trader_pnl_response.py)</code> -- Trader P&L object

**On `Failure`**: `error` is <code>[GetTraderPnlErrorBody](xinsider_com0/errors/get_trader_pnl_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_whale_dataset_status(job_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WhaleDatasetJob, GetWhaleDatasetStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Read queued, running, cancel_requested, ready, failed, reconcile_required, expired or cancelled. Poll only while next_action is poll, after poll_after_s. Ready manifests contain count, content and compressed SHA-256, schema, filters, source, horizon, expiry and replay continuation. Deltas do not retain the finite time filter and can repeat rows; deduplicate by wt_ ID (payload.whale_alert_id when not expanded). This is an insertion feed, not update/delete CDC. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.get_whale_dataset_status(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WhaleDatasetJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWhaleDatasetStatusErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.get_whale_dataset_status(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WhaleDatasetJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWhaleDatasetStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>job_id</code> | <code>int</code> | Dataset job ID returned by submit; another owner or a trader export returns 404. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[WhaleDatasetJob](xinsider_com0/models/whale_dataset_job.py), [GetWhaleDatasetStatusErrorBody](xinsider_com0/errors/get_whale_dataset_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WhaleDatasetJob](xinsider_com0/models/whale_dataset_job.py)</code> -- Owner-scoped dataset lifecycle and immutable manifest when ready.

**On `Failure`**: `error` is <code>[GetWhaleDatasetStatusErrorBody](xinsider_com0/errors/get_whale_dataset_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_trader_export(address: str, *, format_: FormatOrStr | None = Format.JSON, fresh: bool | None = False, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TraderExportJob, SubmitTraderExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queues an async export of the trader's full dataset in the requested format (json default, ndjson, or csv) and returns the job resource. Poll the status route at poll_after_s until terminal is true, then follow the download route while status is 'ready' (until expires_at, 24 hours from submit). Reuse: without fresh=true, a live job for the same trader and format inside its retention window (queued, running, reconcile_required or ready) is returned with 200 instead of a new one, except a job its owner asked to cancel, which is never reused; its data_as_of says what its file is a snapshot of. With fresh=true only a queued job (which has not started reading) is reused; a running, reconciling or ready job is left alone and a new job is reserved, which consumes quota like any new job. Both decisions run under one per-account lock, so two concurrent submits cannot both reserve when one would have reused the other. Quotas are the per-user daily and per-address hourly export caps, keyed on the API key owner so an API key never widens its owner's quota. New full exports select one database read generation before delivery. JSON and NDJSON add export_metadata.generation (id, selected_at, consistency=repeatable_read, source_watermarks for positions, native P&L, categories and all matching trades), position_generation, provider_observations (provider values and observation/revision metadata), category_data_as_of, pnl_date_from/to, pnl_rows, pnl_row_limit (3650), markets_rows, markets_row_limit (50000), summary_basis and trades_basis. Summary counts cover all stored markets; the markets section retains its existing latest-activity 50000-row limit and P&L its earliest-3650-days limit. These are database consistency and section coverage facts, not a claim that providers observed every section simultaneously. CSV appends export_generation, export_selected_at and export_consistency columns. Downloaded objects also expose x-amz-meta-export-generation, x-amz-meta-export-selected-at, x-amz-meta-export-consistency, x-amz-meta-export-trades and x-amz-meta-export-provenance headers, including empty CSV files. Historical artifacts remain unchanged. Select CSV columns by name; JSON/NDJSON readers may ignore the additive fields. A read exceeding 600 seconds or an uncompressed artifact exceeding 2 GiB fails without publishing a partial file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.submit_trader_export("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TraderExportJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitTraderExportErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.submit_trader_export("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TraderExportJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitTraderExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Trader wallet address (0x...), known trader username-style lookup, or trd_-prefixed trader ID emitted by this API. |
| <code>format_</code> | <code>[FormatOrStr](xinsider_com0/models/enums/format.py) \| None</code> | Output serialization. json = full envelope document (default); ndjson = full envelope as line 1 then one trade object per line; csv = flat trades rows only.<br>**Default**: <code>Format.JSON</code> |
| <code>fresh</code> | <code>bool \| None</code> | true: do not reuse a finished, running or reconciling job; only a queued job is reused, so the file is a snapshot read after this submit. Consumes quota when nothing is queued. Default false.<br>**Default**: <code>False</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[TraderExportJob](xinsider_com0/models/trader_export_job.py), [SubmitTraderExportErrorBody](xinsider_com0/errors/submit_trader_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TraderExportJob](xinsider_com0/models/trader_export_job.py)</code> -- A live job for this trader and format inside its retention window already exists and was reused; read its data_as_of and expires_at.

**On `Failure`**: `error` is <code>[SubmitTraderExportErrorBody](xinsider_com0/errors/submit_trader_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def submit_whale_dataset(body: ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[WhaleDatasetJob, SubmitWhaleDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Extract at most 1,000,000 rows and 256 MiB uncompressed; exceeding either bound fails the job and publishes no partial file. Window and filters freeze on admission; rows and source facts freeze on one worker database snapshot. NDJSON uses exact decimal strings, with no current grade or market enrichment. The manifest checkpoint includes already committed arrivals after to plus later/open writers, with intentional overlap. Paid export scope; jobs are private to the credential owner. Shares the 20/day owner export quota and fair worker admission with trader exports; datasets also have a combined 5/hour quota. Three worker attempts, 24-hour retention, no partial download; cancellation consumes its reservation. Coverage is whale alerts, not all provider fills. Sports and esports markets only (#27430): trades on any other market are left out of the file, and a condition_id naming such a market returns 404 not_found with error.reason market_out_of_scope before any job is reserved.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.traders.with_raw_response.submit_whale_dataset(
    ApiV1DatasetsWhaleTradesRequest(
        from_=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
        to=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WhaleDatasetJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitWhaleDatasetErrorBody
```

**Async**

```python
result = await async_client.traders.with_raw_response.submit_whale_dataset(
    ApiV1DatasetsWhaleTradesRequest(
        from_=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
        to=datetime(2024, 1, 15, 9, 30, 0, tzinfo=timezone.utc),
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type WhaleDatasetJob
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubmitWhaleDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApiV1DatasetsWhaleTradesRequest](xinsider_com0/models/api_v1_datasets_whale_trades_request.py) \| [ApiV1DatasetsWhaleTradesRequestDict](xinsider_com0/models/api_v1_datasets_whale_trades_request.py)</code> | Finite past [from, to) window up to 31 days, with optional stable source filters. Identical live normalized requests reuse their job without another reservation. A failed or expired job can be resubmitted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[WhaleDatasetJob](xinsider_com0/models/whale_dataset_job.py), [SubmitWhaleDatasetErrorBody](xinsider_com0/errors/submit_whale_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[WhaleDatasetJob](xinsider_com0/models/whale_dataset_job.py)</code> -- Owner-scoped dataset lifecycle and immutable manifest when ready.

**On `Failure`**: `error` is <code>[SubmitWhaleDatasetErrorBody](xinsider_com0/errors/submit_whale_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UsageApi

> Source: [UsageApi](xinsider_com0/apis/usage_api.py)

<details>
<summary><code>def get_usage(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Usage, GetUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the authenticated caller sliding-window request budget, UTC-day usage and monthly quota. This control-plane endpoint remains available for a valid credential after paid data access lapses and does not increment the primary Redis rate-limit counter, monthly quota or API usage table; it shares a separate 100 reads/minute per-user inspection bucket with GET /api/v1/me. UTC-day totals use finalized quarter-hour rollups plus the disjoint raw interval through request time; unavailable rollup progress returns an error. Late accounting records retain their original UTC day when closed-period usage is read or the monthly budget is rebuilt. Current periods reflect persisted records and remain provisional; quota limits, prices and response fields are unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.usage_api.with_raw_response.get_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Usage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageErrorBody
```

**Async**

```python
result = await async_client.usage_api.with_raw_response.get_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Usage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[Usage](xinsider_com0/models/usage.py), [GetUsageErrorBody](xinsider_com0/errors/get_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Usage](xinsider_com0/models/usage.py)</code> -- Usage budget and counters for the authenticated API key owner.

**On `Failure`**: `error` is <code>[GetUsageErrorBody](xinsider_com0/errors/get_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksApi

> Source: [WebhooksApi](xinsider_com0/apis/webhooks_api.py)

<details>
<summary><code>def activate_webhook_secret(id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksRotateSecretActivateResponse, ActivateWebhookSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Promotes the prepared signing secret to current, returns it once, and signs every delivery with both the new and previous secrets for one hour. Call retire after the receiver has completed its rollout. The current secret remains available through the existing immediate rotate-secret route for emergency replacement.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.activate_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretActivateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateWebhookSecretErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.activate_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretActivateResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ActivateWebhookSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksRotateSecretActivateResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_activate_response.py), [ActivateWebhookSecretErrorBody](xinsider_com0/errors/activate_webhook_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksRotateSecretActivateResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_activate_response.py)</code> -- Webhook destination with the activated signing secret

**On `Failure`**: `error` is <code>[ActivateWebhookSecretErrorBody](xinsider_com0/errors/activate_webhook_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_webhook(body: CreateWebhookRequest | CreateWebhookRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, CreateWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pending HTTPS webhook destination. The response includes one-time signing_secret and verification.token values. Deliveries are not sent until the endpoint is verified, and verification requires the destination to answer 2xx to a signed webhook.verification challenge (see POST /api/v1/webhooks/{id}/verify). The subscribable event_types and their data payload shapes are described by GET /api/v1/webhooks/events; the per-endpoint delivery log is GET /api/v1/webhooks/{id}/deliveries. Export lifecycle event types (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the API-key account that created the export and contain no download URL; use the authorized export status and download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as the other three (each type carries its own LiveEventContract entry; they share the scope value). The other three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade), skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id, wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id, net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window) fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug, game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores, series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status, period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal, changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is where to re-read the whole game after a gap. Delivery signing: each delivery request carries one or more HMAC-SHA256 signatures in the x-0xinsider-signature header as comma-separated v1= candidates. During staged rotation, the current and previous signing secrets are both signed for one hour; while 0xinsider rotates the key every signing secret is derived from, each also signs under the previous key, so the secret you hold keeps verifying. Up to four candidates; accept any valid candidate. Each candidate is HMAC-SHA256(signing_secret, "."). The signed is sent separately as x-0xinsider-timestamp (unix seconds). To verify a delivery: read x-0xinsider-timestamp, reject it if it differs from the current time by more than 300 seconds, recompute each candidate over "." with the active secrets, and compare using a constant-time comparison. Each delivery also carries x-0xinsider-event-id, x-0xinsider-event-type, x-0xinsider-delivery-id, and x-0xinsider-delivery-attempt headers. Retries and disabling: ordinary transient delivery failures use stable jitter between half and the existing 60, 120, 240, 480, 960, 1920 and 3600-second upper bounds (retry_policy.retry_horizon_seconds = 7380); on 408, 429, or 5xx, a valid Retry-After delta-seconds or HTTP-date replaces that one wait and is clamped to 60–3600 seconds, while missing, malformed, past, or non-retryable-response hints use the ordinary schedule. The delivery still has eight attempts (retry_policy.max_attempts), and an eighth failure becomes dead_letter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.create_webhook(
    CreateWebhookRequest(
        name="Production webhook",
        url="https://example.com/0xinsider/webhook",
        event_types=[WebhookEventType.WHALE_TRADES_INSERTED],
    ),
    idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.create_webhook(
    CreateWebhookRequest(
        name="Production webhook",
        url="https://example.com/0xinsider/webhook",
        event_types=[WebhookEventType.WHALE_TRADES_INSERTED],
    ),
    idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateWebhookRequest](xinsider_com0/models/create_webhook_request.py) \| [CreateWebhookRequestDict](xinsider_com0/models/create_webhook_request.py)</code> | Webhook destination to create. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py), [CreateWebhookErrorBody](xinsider_com0/errors/create_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py)</code> -- Webhook destination

**On `Failure`**: `error` is <code>[CreateWebhookErrorBody](xinsider_com0/errors/create_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 409, 413, 415, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_webhook_verification_attempt(id_: int, body: CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksVerificationAttemptsResponse, CreateWebhookVerificationAttemptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Additive asynchronous consent flow; the legacy POST /verify keeps its synchronous 200/422 behavior and retry policy. Commits one durable attempt and returns 202 without awaiting DNS or the receiver. Send the original verification_token. Optional Idempotency-Key replays the original admission response for the same endpoint/token identity; a changed request returns 422 and an in-flight matching key returns 409. Different keys for the same token revision recover the same attempt, including terminal attempts, without new receiver work. Poll status_url for current state; 202 is admission, not activation. A supervised worker sends the existing signed webhook.verification body with an additional verification_attempt_id and x-0xinsider-verification-attempt header, stable across at-least-once retries. Verify the timestamp/raw-body HMAC and answer 2xx. DNS is public-address-pinned; redirects and proxies are refused and response bodies are not read. Timeout/transport/429/5xx failures retry at most 4 attempts, with 5/15/45-second waits, until the earlier token deadline or 15-minute horizon. Other receiver statuses and URL/security refusals are terminal. Activation requires current owner eligibility, endpoint/token/URL/signing identity, unexpired attempt/token and valid lease. Configuration changes or disable/delete cancel obsolete work. Terminal ciphertext is erased; status exposes no token, signing secret, address or receiver body. History is available for 7 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.create_webhook_verification_attempt(
    1,
    CreateWebhookVerificationAttemptRequest(verification_token="whv_example"),
    idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksVerificationAttemptsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookVerificationAttemptErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.create_webhook_verification_attempt(
    1,
    CreateWebhookVerificationAttemptRequest(verification_token="whv_example"),
    idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksVerificationAttemptsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateWebhookVerificationAttemptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>body</code> | <code>[CreateWebhookVerificationAttemptRequest](xinsider_com0/models/create_webhook_verification_attempt_request.py) \| [CreateWebhookVerificationAttemptRequestDict](xinsider_com0/models/create_webhook_verification_attempt_request.py)</code> | Original verification token; never use the signing secret here. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksVerificationAttemptsResponse](xinsider_com0/models/api_v1_webhooks_verification_attempts_response.py), [CreateWebhookVerificationAttemptErrorBody](xinsider_com0/errors/create_webhook_verification_attempt_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksVerificationAttemptsResponse](xinsider_com0/models/api_v1_webhooks_verification_attempts_response.py)</code> -- Durable admission; poll status_url for activation or terminal outcome.

**On `Failure`**: `error` is <code>[CreateWebhookVerificationAttemptErrorBody](xinsider_com0/errors/create_webhook_verification_attempt_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 413, 415, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook(id_: int, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, DeleteWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Soft-deletes a webhook destination owned by the authenticated API key user. Existing delivery audit rows remain retained.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.delete_webhook(1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.delete_webhook(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py), [DeleteWebhookErrorBody](xinsider_com0/errors/delete_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py)</code> -- Webhook destination

**On `Failure`**: `error` is <code>[DeleteWebhookErrorBody](xinsider_com0/errors/delete_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook(id_: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, GetWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one webhook destination owned by the authenticated API key user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhook(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhook(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py), [GetWebhookErrorBody](xinsider_com0/errors/get_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py)</code> -- Webhook destination

**On `Failure`**: `error` is <code>[GetWebhookErrorBody](xinsider_com0/errors/get_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_webhook_verification_attempt(id_: int, attempt_id: UUID, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksVerificationAttemptsResponse, GetWebhookVerificationAttemptErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fresh primary-database status for one attempt owned by the authenticated account and webhook. queued/running means consent is pending; only verified activates the unchanged endpoint after receiver 2xx. failed/cancelled/expired are terminal. Polling never issues a challenge or restarts work. At expiry the read reports expired immediately, even before the worker persists expiry. A missing, deleted or cross-owner endpoint/attempt returns 404. Outcomes and actual HTTP status are sanitized; no token, ciphertext, signing secret, destination address or receiver response body is returned. Terminal history is retained for 7 days.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.get_webhook_verification_attempt(
    1, UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksVerificationAttemptsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookVerificationAttemptErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.get_webhook_verification_attempt(
    1, UUID("00000000-0000-0000-0000-000000000000")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksVerificationAttemptsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebhookVerificationAttemptErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>attempt_id</code> | <code>UUID</code> | Verification attempt UUID returned by admission. Must belong to this webhook and account. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksVerificationAttemptsResponse](xinsider_com0/models/api_v1_webhooks_verification_attempts_response.py), [GetWebhookVerificationAttemptErrorBody](xinsider_com0/errors/get_webhook_verification_attempt_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksVerificationAttemptsResponse](xinsider_com0/models/api_v1_webhooks_verification_attempts_response.py)</code> -- Current sanitized attempt state

**On `Failure`**: `error` is <code>[GetWebhookVerificationAttemptErrorBody](xinsider_com0/errors/get_webhook_verification_attempt_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 413, 415, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_deliveries(id_: int, *, cursor: str | None = None, limit: int | None = 20, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Recent delivery attempts for one webhook destination owned by the authenticated API key user, newest first, with opaque cursor pagination. Returns 404 (identical to an unknown id) when the endpoint is not owned by the caller, so a non-owner cannot tell an owned-but-empty log apart from someone else's endpoint. Delivery rows omit the request body and signing secret. next_attempt_at is when a pending or retry delivery is next attempted; retry_schedule_reason says whether the queue is following receiver_retry_after, transient_failure, permanent_or_auth_failure, manual_redelivery, or configuration_changed; both are null while an attempt is in flight and once the delivery is delivered or dead_letter. A delivery keeps the existing eight-attempt budget, endpoint failure budget, fairness limits, and ordinary 7380-second upper-bound schedule; see POST /api/v1/webhooks for the bounded Retry-After policy. Resend a dead_letter delivery with POST /api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.list_webhook_deliveries(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksDeliveriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookDeliveriesErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.list_webhook_deliveries(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksDeliveriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookDeliveriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor returned as next_cursor by a prior response. Omit to fetch the newest page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum delivery rows to return per page. Out-of-range values are clamped to 1..100.<br>**Default**: <code>20</code> |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksDeliveriesResponse](xinsider_com0/models/api_v1_webhooks_deliveries_response.py), [ListWebhookDeliveriesErrorBody](xinsider_com0/errors/list_webhook_deliveries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksDeliveriesResponse](xinsider_com0/models/api_v1_webhooks_deliveries_response.py)</code> -- Webhook delivery log page

**On `Failure`**: `error` is <code>[ListWebhookDeliveriesErrorBody](xinsider_com0/errors/list_webhook_deliveries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_events(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksEventsResponse, ListWebhookEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Self-describing catalog of every webhook event type: its description, data payload shape, and whether it is active (has a firing producer) or dormant (subscribable but not yet delivered; no event type is dormant today). The catalog is identical for every authenticated key and exposes no owner-scoped data. Pro-only event types (large_trades_inserted, whale_trades_inserted, wallet_grade_changed, suspicious_trade_flagged, insider_radar_flag_raised, sharp_money_flow_detected, smart_money_flow_detected) appear in the catalog but only deliver to API keys on an active Pro subscription. Export lifecycle event types (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are owner-scoped to the API-key account that created the export and contain no download URL; use the authorized export status and download routes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.list_webhook_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookEventsErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.list_webhook_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhookEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksEventsResponse](xinsider_com0/models/api_v1_webhooks_events_response.py), [ListWebhookEventsErrorBody](xinsider_com0/errors/list_webhook_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksEventsResponse](xinsider_com0/models/api_v1_webhooks_events_response.py)</code> -- Webhook event catalog

**On `Failure`**: `error` is <code>[ListWebhookEventsErrorBody](xinsider_com0/errors/list_webhook_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhooks(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksResponse, ListWebhooksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns webhook destinations owned by the authenticated API key user. Deleted endpoints are omitted; an endpoint paused with PATCH or disabled after consecutive failures is listed with status disabled. Subscribable event_types and their payload shapes are described by GET /api/v1/webhooks/events. Export lifecycle event types (export_job_ready, export_job_failed, export_job_expired, export_job_cancelled) are delivered only to the API-key account that created the export and contain no download URL; use the authorized export status and download routes. Four subscribable event types are Pro-only and only deliver to API keys on an active Pro subscription. whale_trades_inserted is one of them, gated by the same SubscriberScope::InsiderOnly mechanism as the other three (each type carries its own LiveEventContract entry; they share the scope value). The other three: wallet_grade_changed (data: wallet, trader_id, old_grade, new_grade, direction (upgrade|downgrade), skill_index, final_score, date) fires on a Pass-2 grade transition; insider_radar_flag_raised (data: trade_id, wallet, trader_id, condition_id, suspicion_score, track, side (yes|no), size, price) fires the first time a trade's suspicion score crosses the radar flag threshold; sharp_money_flow_detected (data: condition_id, net_flow_usd, abs_net_flow_usd, dominant_side (yes|no), grade_floor (S|A|B|C|D|F), whale_trade_count, window) fires when a scheduled scanner detects ranked-trader net flow crossing a threshold (up or down) on a market, and smart_money_flow_detected is its deprecated spelling of the same event. live_sports_updated (data: event_slug, game_id, league, version, changed, observed_at, published_at, status, period, clock, live, ended, scores, series_format, snapshot_url) is ungated and fires as a bounded per-game pulse when a live game's scores, status, period or live/ended state moves: at most one delivery per game per 20 seconds, with a live or ended transition exempt from that interval, and the game clock alone never firing one. version is a durable per-game ordinal, changed lists the material fields that moved since that game's previous delivered pulse, and snapshot_url is where to re-read the whole game after a gap.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.list_webhooks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhooksErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.list_webhooks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebhooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksResponse](xinsider_com0/models/api_v1_webhooks_response.py), [ListWebhooksErrorBody](xinsider_com0/errors/list_webhooks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksResponse](xinsider_com0/models/api_v1_webhooks_response.py)</code> -- Webhook destination list

**On `Failure`**: `error` is <code>[ListWebhooksErrorBody](xinsider_com0/errors/list_webhooks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 408, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def prepare_webhook_secret(id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksRotateSecretPrepareResponse, PrepareWebhookSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pending signing secret while the current secret remains active. Deploy the returned one-time signing_secret to the receiver before calling activate. The response exposes secret_rotation.status=pending; an existing pending secret is returned again so a lost response can be recovered safely.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.prepare_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretPrepareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PrepareWebhookSecretErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.prepare_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretPrepareResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PrepareWebhookSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksRotateSecretPrepareResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_prepare_response.py), [PrepareWebhookSecretErrorBody](xinsider_com0/errors/prepare_webhook_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksRotateSecretPrepareResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_prepare_response.py)</code> -- Webhook destination with the prepared signing secret

**On `Failure`**: `error` is <code>[PrepareWebhookSecretErrorBody](xinsider_com0/errors/prepare_webhook_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def redeliver_webhook_delivery(id_: int, delivery_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksDeliveriesRedeliverResponse, RedeliverWebhookDeliveryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns one dead_letter delivery to the delivery queue with a fresh attempt budget: status becomes pending, attempt_count resets to 0, and next_attempt_at is now, so the delivery worker claims it like any queued delivery, under the same per-owner and per-origin concurrency limits. Use it after a failed delivery exhausts its retries, or after re-enabling an endpoint whose queued deliveries were dead-lettered when it was disabled: PATCH /api/v1/webhooks/{id} {"enabled": true} resends nothing by itself. The resend is signed with the endpoint's current signing secret and sent to its current URL, and keeps the delivery's event_id and idempotency-key header, so a receiver that already processed the event can deduplicate it; x-0xinsider-delivery-attempt starts again at 1. last_response_status and last_error keep the previous failure until the next attempt records its own. Returns 409 when the delivery is already delivered or still queued (pending, retry, or processing), or when the endpoint would not receive it (disabled, not verified, or no longer subscribed to the delivery's event_type); error.message names the step that lets the same request succeed. Returns 404 for an endpoint or delivery the caller does not own, including a delivery removed by the seven-day retention of delivered and dead_letter history.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.redeliver_webhook_delivery(
    1, 1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksDeliveriesRedeliverResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RedeliverWebhookDeliveryErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.redeliver_webhook_delivery(
    1, 1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksDeliveriesRedeliverResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RedeliverWebhookDeliveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>delivery_id</code> | <code>int</code> | Delivery id from GET /api/v1/webhooks/{id}/deliveries. It must belong to the webhook endpoint named by id. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksDeliveriesRedeliverResponse](xinsider_com0/models/api_v1_webhooks_deliveries_redeliver_response.py), [RedeliverWebhookDeliveryErrorBody](xinsider_com0/errors/redeliver_webhook_delivery_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksDeliveriesRedeliverResponse](xinsider_com0/models/api_v1_webhooks_deliveries_redeliver_response.py)</code> -- The requeued delivery, in the same shape as one GET /api/v1/webhooks/{id}/deliveries row.

**On `Failure`**: `error` is <code>[RedeliverWebhookDeliveryErrorBody](xinsider_com0/errors/redeliver_webhook_delivery_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retire_webhook_secret(id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksRotateSecretRetireResponse, RetireWebhookSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Ends the one-hour dual-signature overlap and removes the previous signing secret from future delivery authorization. Call this after the receiver accepts the activated secret. The operation is idempotent and does not return signing_secret.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.retire_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretRetireResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetireWebhookSecretErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.retire_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretRetireResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RetireWebhookSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksRotateSecretRetireResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_retire_response.py), [RetireWebhookSecretErrorBody](xinsider_com0/errors/retire_webhook_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksRotateSecretRetireResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_retire_response.py)</code> -- Webhook destination after the previous signing secret is retired

**On `Failure`**: `error` is <code>[RetireWebhookSecretErrorBody](xinsider_com0/errors/retire_webhook_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rotate_webhook_secret(id_: int, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksRotateSecretResponse, RotateWebhookSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rotates the endpoint signing secret and returns the new signing_secret once in the response. Returns 409 with error.reason=webhook_delivery_in_progress while a live delivery freezes the current signing nonce; retry after it completes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.rotate_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RotateWebhookSecretErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.rotate_webhook_secret(
    1, idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksRotateSecretResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RotateWebhookSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksRotateSecretResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_response.py), [RotateWebhookSecretErrorBody](xinsider_com0/errors/rotate_webhook_secret_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksRotateSecretResponse](xinsider_com0/models/api_v1_webhooks_rotate_secret_response.py)</code> -- Webhook destination

**On `Failure`**: `error` is <code>[RotateWebhookSecretErrorBody](xinsider_com0/errors/rotate_webhook_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_webhook(id_: int, body: UpdateWebhookRequest | UpdateWebhookRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksResponseWithoutHasMore, UpdateWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates name, HTTPS URL, event types, or enabled state. URL changes force pending_verification and return a new verification token; the new destination must answer 2xx to the signed webhook.verification challenge before deliveries resume. A URL change returns 409 with error.reason=webhook_delivery_in_progress while this destination has an active delivery; retry the same mutation after that request completes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.update_webhook(
    1, UpdateWebhookRequest(name="Updated webhook", enabled=True), idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.update_webhook(
    1, UpdateWebhookRequest(name="Updated webhook", enabled=True), idempotency_key="wh_idem_01HX7Y9ZQ4K7Z0Q2E4N6A8C1BF"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksResponseWithoutHasMore
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>body</code> | <code>[UpdateWebhookRequest](xinsider_com0/models/update_webhook_request.py) \| [UpdateWebhookRequestDict](xinsider_com0/models/update_webhook_request.py)</code> | Webhook fields to replace or preserve. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>idempotency_key</code> | <code>str \| None</code> | Optional safe-retry key. Reuse the same value only when retrying the exact same mutation request body; a different body returns 422 and an in-flight matching request returns 409.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py), [UpdateWebhookErrorBody](xinsider_com0/errors/update_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksResponseWithoutHasMore](xinsider_com0/models/api_v1_webhooks_response_without_has_more.py)</code> -- Webhook destination

**On `Failure`**: `error` is <code>[UpdateWebhookErrorBody](xinsider_com0/errors/update_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 409, 413, 415, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_webhook(id_: int, body: VerifyWebhookRequest | VerifyWebhookRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ApiV1WebhooksVerifyResponse, VerifyWebhookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates a pending webhook destination. Two conditions must both hold: the one-time verification token matches and has not expired, AND the destination answers 2xx to a signed challenge this operation POSTs to the endpoint's stored url. The challenge body is {"type":"webhook.verification","token":"","webhook_id":}. It carries x-0xinsider-event-type: webhook.verification plus the same x-0xinsider-timestamp and x-0xinsider-signature headers a delivery carries, signed with that endpoint's signing_secret, so verify it exactly as you verify a delivery. Answer any 2xx within 10 seconds; the challenge response body is never read, and the challenge follows no redirects. A status outside 2xx, no answer within 10 seconds, or a url that does not resolve to a publicly routable address leaves status at pending_verification and returns 422. The token alone never activates an endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.webhooks_api.with_raw_response.verify_webhook(1, VerifyWebhookRequest(verification_token="whv_example"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyWebhookErrorBody
```

**Async**

```python
result = await async_client.webhooks_api.with_raw_response.verify_webhook(
    1, VerifyWebhookRequest(verification_token="whv_example")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ApiV1WebhooksVerifyResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>int</code> | Webhook endpoint id owned by the authenticated API key user. |
| <code>body</code> | <code>[VerifyWebhookRequest](xinsider_com0/models/verify_webhook_request.py) \| [VerifyWebhookRequestDict](xinsider_com0/models/verify_webhook_request.py)</code> | One-time verification token for the pending webhook. |
| <code>x_query_validation</code> | <code>[XQueryValidationOrStr](xinsider_com0/models/enums/x_query_validation.py) \| None</code> | Opt into strict query-name validation. The default is compatible: unknown names are ignored and reported in X-Query-Ignored. With strict, an unknown name returns 400 bad_request with error.reason unknown_query_parameter before the handler runs, including when its percent escape is incomplete.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xinsider_com0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](xinsider_com0/core/results.py)&#91;[ApiV1WebhooksVerifyResponse](xinsider_com0/models/api_v1_webhooks_verify_response.py), [VerifyWebhookErrorBody](xinsider_com0/errors/verify_webhook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ApiV1WebhooksVerifyResponse](xinsider_com0/models/api_v1_webhooks_verify_response.py)</code> -- Webhook destination

**On `Failure`**: `error` is <code>[VerifyWebhookErrorBody](xinsider_com0/errors/verify_webhook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 402, 403, 404, 408, 413, 415, 422, 423, 429, 500, 503 | <code>[ApiErrorModel](xinsider_com0/models/api_error_model.py)</code> |
| anything unmapped | <code>[RawError](xinsider_com0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

