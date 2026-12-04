<!-- Generated file — do not edit; regenerated with the SDK. -->

# Content — operations

Accessor: `client.content` · Source: `xinsider_com0/apis/content.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.content.search_content

- **Route**: `GET /api/v1/content/search`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def search_content(q: str, *, limit: int | None = 10, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1ContentSearchResponse`
- **Returns (raw)**: `ApiResult[ApiV1ContentSearchResponse, SearchContentErrorBody]`
- **Error**: `SearchContentErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1ContentSearchResponse` | `xinsider_com0/models/api_v1_content_search_response.py` |
| `SearchContentErrorBody` | `xinsider_com0/errors/search_content_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

