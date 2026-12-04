<!-- Generated file — do not edit; regenerated with the SDK. -->

# LargeTrades — operations

Accessor: `client.large_trades` · Source: `xinsider_com0/apis/large_trades.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.large_trades.get_large_trade

- **Route**: `GET /api/v1/large-trades/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_large_trade(id_: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1LargeTradesResponseGetLargeTrade`
- **Returns (raw)**: `ApiResult[ApiV1LargeTradesResponseGetLargeTrade, GetLargeTradeErrorBody]`
- **Error**: `GetLargeTradeErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1LargeTradesResponseGetLargeTrade` | `xinsider_com0/models/api_v1_large_trades_response_get_large_trade.py` |
| `GetLargeTradeErrorBody` | `xinsider_com0/errors/get_large_trade_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.get_whale_trade

- **Route**: `GET /api/v1/whale-trades/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_whale_trade(id_: str, *, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1WhaleTradesResponseGetWhaleTrade`
- **Returns (raw)**: `ApiResult[ApiV1WhaleTradesResponseGetWhaleTrade, GetWhaleTradeErrorBody]`
- **Error**: `GetWhaleTradeErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1WhaleTradesResponseGetWhaleTrade` | `xinsider_com0/models/api_v1_whale_trades_response_get_whale_trade.py` |
| `GetWhaleTradeErrorBody` | `xinsider_com0/errors/get_whale_trade_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_large_trade_counterparty_executions

- **Route**: `GET /api/v1/large-trades/{id}/counterparties/executions`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_large_trade_counterparty_executions(id_: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `snapshot_id`
- **Params**: `id_` — path `id` · `snapshot_id` — query · `cursor` — query · `limit` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1LargeTradesCounterpartiesExecutionsResponse`
- **Returns (raw)**: `ApiResult[ApiV1LargeTradesCounterpartiesExecutionsResponse, ListLargeTradeCounterpartyExecutionsErrorBody]`
- **Error**: `ListLargeTradeCounterpartyExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1LargeTradesCounterpartiesExecutionsResponse` | `xinsider_com0/models/api_v1_large_trades_counterparties_executions_response.py` |
| `ListLargeTradeCounterpartyExecutionsErrorBody` | `xinsider_com0/errors/list_large_trade_counterparty_executions_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_large_trade_counterparty_makers

- **Route**: `GET /api/v1/large-trades/{id}/counterparties/executions/{execution_id}/makers`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_large_trade_counterparty_makers(id_: str, execution_id: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `execution_id`, `snapshot_id`
- **Params**: `id_` — path `id` · `execution_id` — path · `snapshot_id` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiV1LargeTradesCounterpartiesExecutionsMakersResponse`
- **Returns (raw)**: `ApiResult[ApiV1LargeTradesCounterpartiesExecutionsMakersResponse, ListLargeTradeCounterpartyMakersErrorBody]`
- **Error**: `ListLargeTradeCounterpartyMakersErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1LargeTradesCounterpartiesExecutionsMakersResponse` | `xinsider_com0/models/api_v1_large_trades_counterparties_executions_makers_response.py` |
| `ListLargeTradeCounterpartyMakersErrorBody` | `xinsider_com0/errors/list_large_trade_counterparty_makers_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_large_trade_history

- **Route**: `GET /api/v1/large-trades/history`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_large_trade_history(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, condition_id: str | None = None, trader: str | None = None, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, platform: PlatformOrStr | None = None, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_size` — query · `condition_id` — query · `trader` — query · `category` — query · `min_grade` — query · `suspicious_only` — query · `platform` — query · `from_` — query `from` · `to` — query · `min_market_volume_share` — query · `sort` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1LargeTradesHistoryResponse`
- **Returns (raw)**: `ApiResult[ApiV1LargeTradesHistoryResponse, ListLargeTradeHistoryErrorBody]`
- **Error**: `ListLargeTradeHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `PlatformOrStr` | `xinsider_com0/models/enums/platform.py` |
| `Sort0XinsiderComLargeTradesApiOrStr` | `xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1LargeTradesHistoryResponse` | `xinsider_com0/models/api_v1_large_trades_history_response.py` |
| `ListLargeTradeHistoryErrorBody` | `xinsider_com0/errors/list_large_trade_history_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_large_trades

- **Route**: `GET /api/v1/large-trades`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_large_trades(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, since: str | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_size` — query · `category` — query · `min_grade` — query · `suspicious_only` — query · `min_market_volume_share` — query · `sort` — query · `since` — query · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1LargeTradesResponse`
- **Returns (raw)**: `ApiResult[ApiV1LargeTradesResponse, ListLargeTradesErrorBody]`
- **Error**: `ListLargeTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `Sort0XinsiderComLargeTradesApiOrStr` | `xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py` |
| `ApiV1LargeTradesResponse` | `xinsider_com0/models/api_v1_large_trades_response.py` |
| `ListLargeTradesErrorBody` | `xinsider_com0/errors/list_large_trades_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_whale_trade_counterparty_executions

- **Route**: `GET /api/v1/whale-trades/{id}/counterparties/executions`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_whale_trade_counterparty_executions(id_: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `snapshot_id`
- **Params**: `id_` — path `id` · `snapshot_id` — query · `cursor` — query · `limit` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1WhaleTradesCounterpartiesExecutionsResponse`
- **Returns (raw)**: `ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsResponse, ListWhaleTradeCounterpartyExecutionsErrorBody]`
- **Error**: `ListWhaleTradeCounterpartyExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WhaleTradesCounterpartiesExecutionsResponse` | `xinsider_com0/models/api_v1_whale_trades_counterparties_executions_response.py` |
| `ListWhaleTradeCounterpartyExecutionsErrorBody` | `xinsider_com0/errors/list_whale_trade_counterparty_executions_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_whale_trade_counterparty_makers

- **Route**: `GET /api/v1/whale-trades/{id}/counterparties/executions/{execution_id}/makers`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_whale_trade_counterparty_makers(id_: str, execution_id: str, snapshot_id: str, *, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `execution_id`, `snapshot_id`
- **Params**: `id_` — path `id` · `execution_id` — path · `snapshot_id` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse`
- **Returns (raw)**: `ApiResult[ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse, ListWhaleTradeCounterpartyMakersErrorBody]`
- **Error**: `ListWhaleTradeCounterpartyMakersErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse` | `xinsider_com0/models/api_v1_whale_trades_counterparties_executions_makers_response.py` |
| `ListWhaleTradeCounterpartyMakersErrorBody` | `xinsider_com0/errors/list_whale_trade_counterparty_makers_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_whale_trade_history

- **Route**: `GET /api/v1/whale-trades/history`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_whale_trade_history(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, condition_id: str | None = None, trader: str | None = None, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, platform: PlatformOrStr | None = None, from_: RFC3339DateTime | None = None, to: RFC3339DateTime | None = None, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_size` — query · `condition_id` — query · `trader` — query · `category` — query · `min_grade` — query · `suspicious_only` — query · `platform` — query · `from_` — query `from` · `to` — query · `min_market_volume_share` — query · `sort` — query · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1WhaleTradesHistoryResponse`
- **Returns (raw)**: `ApiResult[ApiV1WhaleTradesHistoryResponse, ListWhaleTradeHistoryErrorBody]`
- **Error**: `ListWhaleTradeHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `PlatformOrStr` | `xinsider_com0/models/enums/platform.py` |
| `Sort0XinsiderComLargeTradesApiOrStr` | `xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py` |
| `ApiV1WhaleTradesHistoryResponse` | `xinsider_com0/models/api_v1_whale_trades_history_response.py` |
| `ListWhaleTradeHistoryErrorBody` | `xinsider_com0/errors/list_whale_trade_history_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.large_trades.list_whale_trades

- **Route**: `GET /api/v1/whale-trades`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_whale_trades(*, limit: int | None = 20, cursor: str | None = None, min_size: float | None = 5000.0, category: str | None = None, min_grade: MinGradeOrStr | None = None, suspicious_only: bool | None = False, min_market_volume_share: float | None = None, sort: Sort0XinsiderComLargeTradesApiOrStr | None = Sort0XinsiderComLargeTradesApi.RECENT, since: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `min_size` — query · `category` — query · `min_grade` — query · `suspicious_only` — query · `min_market_volume_share` — query · `sort` — query · `since` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1WhaleTradesResponse`
- **Returns (raw)**: `ApiResult[ApiV1WhaleTradesResponse, ListWhaleTradesErrorBody]`
- **Error**: `ListWhaleTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MinGradeOrStr` | `xinsider_com0/models/enums/min_grade.py` |
| `Sort0XinsiderComLargeTradesApiOrStr` | `xinsider_com0/models/enums/sort0_xinsider_com_large_trades_api.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WhaleTradesResponse` | `xinsider_com0/models/api_v1_whale_trades_response.py` |
| `ListWhaleTradesErrorBody` | `xinsider_com0/errors/list_whale_trades_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

