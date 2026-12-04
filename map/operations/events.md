<!-- Generated file — do not edit; regenerated with the SDK. -->

# Events — operations

Accessor: `client.events` · Source: `xinsider_com0/apis/events.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.events.get_event_replay_since

- **Route**: `GET /api/v1/events/feed/since`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_event_replay_since(*, cursor: str | None = None, limit: int | None = 50, trader: str | None = None, condition_id: str | None = None, min_grade: MinGradeGetEventReplaySinceOrStr | None = None, min_size: MinSize | MinSizeDict | None = None, expand: list[ExpandGetEventReplaySinceOrStr] | None = None, expand_query: list[ExpandOrStr] | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query · `limit` — query · `trader` — query · `condition_id` — query · `min_grade` — query · `min_size` — query · `expand` — query `expand[]` · `expand_query` — query `expand` · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1EventsFeedSinceResponse`
- **Returns (raw)**: `ApiResult[ApiV1EventsFeedSinceResponse, GetEventReplaySinceErrorBody]`
- **Error**: `GetEventReplaySinceErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeGetEventReplaySinceOrStr` | `xinsider_com0/models/enums/min_grade_get_event_replay_since.py` |
| `MinSize` | `xinsider_com0/models/unions/min_size.py` |
| `MinSizeDict` | `xinsider_com0/models/unions/min_size.py` |
| `ExpandGetEventReplaySinceOrStr` | `xinsider_com0/models/enums/expand_get_event_replay_since.py` |
| `ExpandOrStr` | `xinsider_com0/models/enums/expand.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1EventsFeedSinceResponse` | `xinsider_com0/models/api_v1_events_feed_since_response.py` |
| `GetEventReplaySinceErrorBody` | `xinsider_com0/errors/get_event_replay_since_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

