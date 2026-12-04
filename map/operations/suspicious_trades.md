<!-- Generated file — do not edit; regenerated with the SDK. -->

# SuspiciousTrades — operations

Accessor: `client.suspicious_trades` · Source: `xinsider_com0/apis/suspicious_trades.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.suspicious_trades.get_suspicious_trade

- **Route**: `GET /api/v1/suspicious-trades/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_suspicious_trade(id_: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1SuspiciousTradesResponseGetSuspiciousTrade`
- **Returns (raw)**: `ApiResult[ApiV1SuspiciousTradesResponseGetSuspiciousTrade, GetSuspiciousTradeErrorBody]`
- **Error**: `GetSuspiciousTradeErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1SuspiciousTradesResponseGetSuspiciousTrade` | `xinsider_com0/models/api_v1_suspicious_trades_response_get_suspicious_trade.py` |
| `GetSuspiciousTradeErrorBody` | `xinsider_com0/errors/get_suspicious_trade_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.suspicious_trades.list_suspicious_trades

- **Route**: `GET /api/v1/suspicious-trades`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_suspicious_trades(*, limit: int | None = 20, cursor: str | None = None, min_suspicion: float | None = 0.0, severity: SeverityOrStr | None = None, mode: ModeOrStr | None = Mode.LIVE, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_suspicion` — query · `severity` — query · `mode` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1SuspiciousTradesResponse`
- **Returns (raw)**: `ApiResult[ApiV1SuspiciousTradesResponse, ListSuspiciousTradesErrorBody]`
- **Error**: `ListSuspiciousTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SeverityOrStr` | `xinsider_com0/models/enums/severity.py` |
| `ModeOrStr` | `xinsider_com0/models/enums/mode.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1SuspiciousTradesResponse` | `xinsider_com0/models/api_v1_suspicious_trades_response.py` |
| `ListSuspiciousTradesErrorBody` | `xinsider_com0/errors/list_suspicious_trades_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

