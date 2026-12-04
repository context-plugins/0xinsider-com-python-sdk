<!-- Generated file — do not edit; regenerated with the SDK. -->

# LargePositions — operations

Accessor: `client.large_positions` · Source: `xinsider_com0/apis/large_positions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.large_positions.list_large_positions

- **Route**: `GET /api/v1/large-positions`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_large_positions(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = None, category: str | None = None, min_grade: MinGradeOrStr | None = None, condition_id: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_size` — query · `category` — query · `min_grade` — query · `condition_id` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1LargePositionsResponse`
- **Returns (raw)**: `ApiResult[ApiV1LargePositionsResponse, ListLargePositionsErrorBody]`
- **Error**: `ListLargePositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1LargePositionsResponse` | `xinsider_com0/models/api_v1_large_positions_response.py` |
| `ListLargePositionsErrorBody` | `xinsider_com0/errors/list_large_positions_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

