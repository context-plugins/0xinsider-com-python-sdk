<!-- Generated file — do not edit; regenerated with the SDK. -->

# PickOfTheDayApi — operations

Accessor: `client.pick_of_the_day_api` · Source: `xinsider_com0/apis/pick_of_the_day_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pick_of_the_day_api.get_pick_of_the_day

- **Route**: `GET /api/v1/pick-of-the-day`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_pick_of_the_day(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1PickOfTheDayResponse`
- **Returns (raw)**: `ApiResult[ApiV1PickOfTheDayResponse, GetPickOfTheDayErrorBody]`
- **Error**: `GetPickOfTheDayErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1PickOfTheDayResponse` | `xinsider_com0/models/api_v1_pick_of_the_day_response.py` |
| `GetPickOfTheDayErrorBody` | `xinsider_com0/errors/get_pick_of_the_day_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.pick_of_the_day_api.get_pick_of_the_day_archive

- **Route**: `GET /api/v1/pick-of-the-day/archive`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_pick_of_the_day_archive(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1PickOfTheDayArchiveResponse`
- **Returns (raw)**: `ApiResult[ApiV1PickOfTheDayArchiveResponse, GetPickOfTheDayArchiveErrorBody]`
- **Error**: `GetPickOfTheDayArchiveErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1PickOfTheDayArchiveResponse` | `xinsider_com0/models/api_v1_pick_of_the_day_archive_response.py` |
| `GetPickOfTheDayArchiveErrorBody` | `xinsider_com0/errors/get_pick_of_the_day_archive_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.pick_of_the_day_api.get_pick_of_the_day_ledger

- **Route**: `GET /api/v1/pick-of-the-day/ledger`
- **Server**: `default`
- **Signature**: `def get_pick_of_the_day_ledger(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1PickOfTheDayLedgerResponse`
- **Returns (raw)**: `ApiResult[ApiV1PickOfTheDayLedgerResponse, GetPickOfTheDayLedgerErrorBody]`
- **Error**: `GetPickOfTheDayLedgerErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1PickOfTheDayLedgerResponse` | `xinsider_com0/models/api_v1_pick_of_the_day_ledger_response.py` |
| `GetPickOfTheDayLedgerErrorBody` | `xinsider_com0/errors/get_pick_of_the_day_ledger_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.pick_of_the_day_api.get_pick_of_the_day_ledger_entry

- **Route**: `GET /api/v1/pick-of-the-day/ledger/{pick_id}`
- **Server**: `default`
- **Signature**: `def get_pick_of_the_day_ledger_entry(pick_id: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `pick_id`
- **Params**: `pick_id` — path · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry`
- **Returns (raw)**: `ApiResult[ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry, GetPickOfTheDayLedgerEntryErrorBody]`
- **Error**: `GetPickOfTheDayLedgerEntryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 404, 408, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry` | `xinsider_com0/models/api_v1_pick_of_the_day_ledger_response_get_pick_of_the_day_ledger_entry.py` |
| `GetPickOfTheDayLedgerEntryErrorBody` | `xinsider_com0/errors/get_pick_of_the_day_ledger_entry_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

