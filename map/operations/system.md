<!-- Generated file — do not edit; regenerated with the SDK. -->

# System — operations

Accessor: `client.system` · Source: `xinsider_com0/apis/system.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.system.get_api_discovery

- **Route**: `GET /api/v1`
- **Server**: `default`
- **Signature**: `def get_api_discovery(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1Response`
- **Returns (raw)**: `ApiResult[ApiV1Response, GetApiDiscoveryErrorBody]`
- **Error**: `GetApiDiscoveryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1Response` | `xinsider_com0/models/api_v1_response.py` |
| `GetApiDiscoveryErrorBody` | `xinsider_com0/errors/get_api_discovery_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.system.get_coverage

- **Route**: `GET /api/v1/coverage`
- **Server**: `default`
- **Signature**: `def get_coverage(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1CoverageResponse`
- **Returns (raw)**: `ApiResult[ApiV1CoverageResponse, GetCoverageErrorBody]`
- **Error**: `GetCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1CoverageResponse` | `xinsider_com0/models/api_v1_coverage_response.py` |
| `GetCoverageErrorBody` | `xinsider_com0/errors/get_coverage_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.system.get_health

- **Route**: `GET /api/v1/health`
- **Server**: `default`
- **Signature**: `def get_health(*, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1HealthResponse`
- **Returns (raw)**: `ApiResult[ApiV1HealthResponse, GetHealthErrorBody]`
- **Error**: `GetHealthErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1HealthResponse` | `xinsider_com0/models/api_v1_health_response.py` |
| `GetHealthErrorBody` | `xinsider_com0/errors/get_health_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.system.get_platforms

- **Route**: `GET /api/v1/platforms`
- **Server**: `default`
- **Signature**: `def get_platforms(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1PlatformsResponse`
- **Returns (raw)**: `ApiResult[ApiV1PlatformsResponse, GetPlatformsErrorBody]`
- **Error**: `GetPlatformsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1PlatformsResponse` | `xinsider_com0/models/api_v1_platforms_response.py` |
| `GetPlatformsErrorBody` | `xinsider_com0/errors/get_platforms_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.system.redirect_api_openapi_spec

- **Route**: `GET /api/v1/openapi.json`
- **Server**: `default`
- **Signature**: `def redirect_api_openapi_spec(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RedirectApiOpenapiSpecErrorBody]`
- **Error**: `RedirectApiOpenapiSpecErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `RedirectApiOpenapiSpecErrorBody` | `xinsider_com0/errors/redirect_api_openapi_spec_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

