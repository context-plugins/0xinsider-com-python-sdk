<!-- Generated file — do not edit; regenerated with the SDK. -->

# Positions — operations

Accessor: `client.positions` · Source: `xinsider_com0/apis/positions.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.positions.list_positions

- **Route**: `GET /api/v1/positions`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_positions(*, limit: int | None = 20, cursor: str | None = None, consistency: ConsistencyOrStr | None = Consistency.LIVE, min_size: float | None = 100.0, category: str | None = None, condition_id: str | None = None, wallet: list[str] | None = None, wallet_query: list[str] | None = None, min_grade: MinGradeOrStr | None = None, side: SideListPositionsOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `consistency` — query · `min_size` — query · `category` — query · `condition_id` — query · `wallet` — query · `wallet_query` — query `wallet[]` · `min_grade` — query · `side` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1PositionsResponse`
- **Returns (raw)**: `ApiResult[ApiV1PositionsResponse, ListPositionsErrorBody]`
- **Error**: `ListPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConsistencyOrStr` | `xinsider_com0/models/enums/consistency.py` |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `SideListPositionsOrStr` | `xinsider_com0/models/enums/side_list_positions.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1PositionsResponse` | `xinsider_com0/models/api_v1_positions_response.py` |
| `ListPositionsErrorBody` | `xinsider_com0/errors/list_positions_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

