<!-- Generated file — do not edit; regenerated with the SDK. -->

# Combos — operations

Accessor: `client.combos` · Source: `xinsider_com0/apis/combos.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.combos.get_combo

- **Route**: `GET /api/v1/combos/{condition_id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_combo(condition_id: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ComboResponse`
- **Returns (raw)**: `ApiResult[ComboResponse, GetComboErrorBody]`
- **Error**: `GetComboErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ComboResponse` | `xinsider_com0/models/combo_response.py` |
| `GetComboErrorBody` | `xinsider_com0/errors/get_combo_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.combos.get_combos_summary

- **Route**: `GET /api/v1/combos/summary`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_combos_summary(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `CombosSummaryResponse`
- **Returns (raw)**: `ApiResult[CombosSummaryResponse, GetCombosSummaryErrorBody]`
- **Error**: `GetCombosSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `CombosSummaryResponse` | `xinsider_com0/models/combos_summary_response.py` |
| `GetCombosSummaryErrorBody` | `xinsider_com0/errors/get_combos_summary_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.combos.list_combo_fills

- **Route**: `GET /api/v1/combos/fills`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_combo_fills(*, result: str | None = None, legs: str | None = None, min_stake: int | None = 0, min_multiplier: int | None = 0, grades: str | None = None, sports: str | None = None, sort: SortOrStr | None = Sort.RECENT, window: WindowOrStr | None = None, limit: int | None = 50, cursor: str | None = None, offset: int | None = 0, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `result` — query · `legs` — query · `min_stake` — query · `min_multiplier` — query · `grades` — query · `sports` — query · `sort` — query · `window` — query · `limit` — query · `cursor` — query · `offset` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ComboFillsResponse`
- **Returns (raw)**: `ApiResult[ComboFillsResponse, ListComboFillsErrorBody]`
- **Error**: `ListComboFillsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrStr` | `xinsider_com0/models/enums/sort.py` |
| `WindowOrStr` | `xinsider_com0/models/enums/window.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ComboFillsResponse` | `xinsider_com0/models/combo_fills_response.py` |
| `ListComboFillsErrorBody` | `xinsider_com0/errors/list_combo_fills_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

