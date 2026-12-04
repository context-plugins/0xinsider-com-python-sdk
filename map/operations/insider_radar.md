<!-- Generated file — do not edit; regenerated with the SDK. -->

# InsiderRadar — operations

Accessor: `client.insider_radar` · Source: `xinsider_com0/apis/insider_radar.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.insider_radar.get_insider_radar_flag

- **Route**: `GET /api/v1/insider-radar/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_insider_radar_flag(id_: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1InsiderRadarResponseGetInsiderRadarFlag`
- **Returns (raw)**: `ApiResult[ApiV1InsiderRadarResponseGetInsiderRadarFlag, GetInsiderRadarFlagErrorBody]`
- **Error**: `GetInsiderRadarFlagErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1InsiderRadarResponseGetInsiderRadarFlag` | `xinsider_com0/models/api_v1_insider_radar_response_get_insider_radar_flag.py` |
| `GetInsiderRadarFlagErrorBody` | `xinsider_com0/errors/get_insider_radar_flag_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.insider_radar.list_insider_radar

- **Route**: `GET /api/v1/insider-radar`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_insider_radar(*, limit: int | None = 20, cursor: str | None = None, min_suspicion: float | None = 0.0, severity: SeverityOrStr | None = None, mode: ModeOrStr | None = Mode.LIVE, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_suspicion` — query · `severity` — query · `mode` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1InsiderRadarResponse`
- **Returns (raw)**: `ApiResult[ApiV1InsiderRadarResponse, ListInsiderRadarErrorBody]`
- **Error**: `ListInsiderRadarErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SeverityOrStr` | `xinsider_com0/models/enums/severity.py` |
| `ModeOrStr` | `xinsider_com0/models/enums/mode.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1InsiderRadarResponse` | `xinsider_com0/models/api_v1_insider_radar_response.py` |
| `ListInsiderRadarErrorBody` | `xinsider_com0/errors/list_insider_radar_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

