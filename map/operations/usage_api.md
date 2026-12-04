<!-- Generated file — do not edit; regenerated with the SDK. -->

# UsageApi — operations

Accessor: `client.usage_api` · Source: `xinsider_com0/apis/usage_api.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.usage_api.get_usage

- **Route**: `GET /api/v1/usage`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_usage(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `Usage`
- **Returns (raw)**: `ApiResult[Usage, GetUsageErrorBody]`
- **Error**: `GetUsageErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 403, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `Usage` | `xinsider_com0/models/usage.py` |
| `GetUsageErrorBody` | `xinsider_com0/errors/get_usage_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

