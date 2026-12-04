<!-- Generated file — do not edit; regenerated with the SDK. -->

# Streaming — operations

Accessor: `client.streaming` · Source: `xinsider_com0/apis/streaming.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.streaming.get_stream

- **Route**: `GET /api/v1/stream`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_stream(*, last_event_id_query: str | None = None, seq: str | None = None, event: str | None = None, condition_id: str | None = None, min_grade: MinGradeOrStr | None = None, wallet: str | None = None, min_size: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, last_event_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `last_event_id_query` — query `last_event_id` · `seq` — query · `event` — query · `condition_id` — query · `min_grade` — query · `wallet` — query · `min_size` — query · `x_query_validation` — header `X-Query-Validation` · `last_event_id` — header `Last-Event-ID`
- **Returns (parsed)**: `EventStream[str]`
- **Returns (raw)**: `ApiResult[EventStream[str], GetStreamErrorBody]`
- **Error**: `GetStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `GetStreamErrorBody` | `xinsider_com0/errors/get_stream_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

