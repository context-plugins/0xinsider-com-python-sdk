<!-- Generated file — do not edit; regenerated with the SDK. -->

# Markets — operations

Accessor: `client.markets` · Source: `xinsider_com0/apis/markets.py` · 17 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.markets.batch_get_market_flow

- **Route**: `POST /api/v1/markets/flow/batch`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def batch_get_market_flow(body: ApiV1MarketsFlowBatchRequest | ApiV1MarketsFlowBatchRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `body` — JSON body
- **Returns (parsed)**: `ApiV1MarketsFlowBatchResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketsFlowBatchResponse, BatchGetMarketFlowErrorBody]`
- **Error**: `BatchGetMarketFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 413, 415, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1MarketsFlowBatchRequest` | `xinsider_com0/models/api_v1_markets_flow_batch_request.py` |
| `ApiV1MarketsFlowBatchRequestDict` | `xinsider_com0/models/api_v1_markets_flow_batch_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketsFlowBatchResponse` | `xinsider_com0/models/api_v1_markets_flow_batch_response.py` |
| `BatchGetMarketFlowErrorBody` | `xinsider_com0/errors/batch_get_market_flow_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.batch_get_market_intel

- **Route**: `POST /api/v1/markets/intel/batch`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def batch_get_market_intel(body: ApiV1MarketsIntelBatchRequest | ApiV1MarketsIntelBatchRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `body` — JSON body
- **Returns (parsed)**: `ApiV1MarketsIntelBatchResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketsIntelBatchResponse, BatchGetMarketIntelErrorBody]`
- **Error**: `BatchGetMarketIntelErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 413, 415, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1MarketsIntelBatchRequest` | `xinsider_com0/models/api_v1_markets_intel_batch_request.py` |
| `ApiV1MarketsIntelBatchRequestDict` | `xinsider_com0/models/api_v1_markets_intel_batch_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketsIntelBatchResponse` | `xinsider_com0/models/api_v1_markets_intel_batch_response.py` |
| `BatchGetMarketIntelErrorBody` | `xinsider_com0/errors/batch_get_market_intel_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.explore_markets

- **Route**: `GET /api/v1/markets/explore`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def explore_markets(*, category: str | None = None, status: StatusActiveAllOrStr | None = StatusActiveAll.ALL, platform: Platform0XinsiderComMarketsApiOrStr | None = Platform0XinsiderComMarketsApi.POLYMARKET, sort: Sort0XinsiderComMarketsApiOrStr | None = Sort0XinsiderComMarketsApi.TRENDING, cursor: str | None = None, limit: int | None = 24, q: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `category` — query · `status` — query · `platform` — query · `sort` — query · `cursor` — query · `limit` — query · `q` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketsExploreResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketsExploreResponse, ExploreMarketsErrorBody]`
- **Error**: `ExploreMarketsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActiveAllOrStr` | `xinsider_com0/models/enums/status_active_all.py` |
| `Platform0XinsiderComMarketsApiOrStr` | `xinsider_com0/models/enums/platform0_xinsider_com_markets_api.py` |
| `Sort0XinsiderComMarketsApiOrStr` | `xinsider_com0/models/enums/sort0_xinsider_com_markets_api.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketsExploreResponse` | `xinsider_com0/models/api_v1_markets_explore_response.py` |
| `ExploreMarketsErrorBody` | `xinsider_com0/errors/explore_markets_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_edge_hunter

- **Route**: `GET /api/v1/edge-hunter`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_edge_hunter(*, view: ViewOrStr | None = View.BOARD, category: str | None = None, cohort: CohortGetEdgeHunterOrStr | None = None, admission: AdmissionGetEdgeHunterOrStr | None = None, min_grade: MinGradeVariantEjgovvOrStr | None = None, limit: int | None = 20, cursor: str | None = None, horizon_hours: int | None = None, kind: KindSportsOrStr | None = None, sports: list[str] | None = None, leagues: list[str] | None = None, market_types: list[str] | None = None, condition_ids: list[str] | None = None, event_slugs: list[str] | None = None, series_slugs: list[str] | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `view` — query · `category` — query · `cohort` — query · `admission` — query · `min_grade` — query · `limit` — query · `cursor` — query · `horizon_hours` — query · `kind` — query · `sports` — query · `leagues` — query · `market_types` — query · `condition_ids` — query · `event_slugs` — query · `series_slugs` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1EdgeHunterResponse`
- **Returns (raw)**: `ApiResult[ApiV1EdgeHunterResponse, GetEdgeHunterErrorBody]`
- **Error**: `GetEdgeHunterErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ViewOrStr` | `xinsider_com0/models/enums/view.py` |
| `CohortGetEdgeHunterOrStr` | `xinsider_com0/models/enums/cohort_get_edge_hunter.py` |
| `AdmissionGetEdgeHunterOrStr` | `xinsider_com0/models/enums/admission_get_edge_hunter.py` |
| `MinGradeVariantEjgovvOrStr` | `xinsider_com0/models/enums/min_grade_variant_ejgovv.py` |
| `KindSportsOrStr` | `xinsider_com0/models/enums/kind_sports.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1EdgeHunterResponse` | `xinsider_com0/models/unions/api_v1_edge_hunter_response.py` |
| `GetEdgeHunterErrorBody` | `xinsider_com0/errors/get_edge_hunter_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_market_candles

- **Route**: `GET /api/v1/market/{condition_id}/candles`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_market_candles(condition_id: str, *, resolution: ResolutionGetMarketCandlesOrStr | None = ResolutionGetMarketCandles._1D, from_: int | None = None, to: int | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `resolution` — query · `from_` — query `from` · `to` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketCandlesResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketCandlesResponse, GetMarketCandlesErrorBody]`
- **Error**: `GetMarketCandlesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResolutionGetMarketCandlesOrStr` | `xinsider_com0/models/enums/resolution_get_market_candles.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketCandlesResponse` | `xinsider_com0/models/api_v1_market_candles_response.py` |
| `GetMarketCandlesErrorBody` | `xinsider_com0/errors/get_market_candles_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_market_context_markdown

- **Route**: `GET /api/v1/market/{condition_id}/context.md`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_market_context_markdown(condition_id: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, GetMarketContextMarkdownErrorBody]`
- **Error**: `GetMarketContextMarkdownErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `GetMarketContextMarkdownErrorBody` | `xinsider_com0/errors/get_market_context_markdown_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_market_flow

- **Route**: `GET /api/v1/market/{condition_id}/flow`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_market_flow(condition_id: str, *, timeframe: TimeframeOrStr | None = Timeframe._24H, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `timeframe` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketFlowResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketFlowResponse, GetMarketFlowErrorBody]`
- **Error**: `GetMarketFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeframeOrStr` | `xinsider_com0/models/enums/timeframe.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketFlowResponse` | `xinsider_com0/models/api_v1_market_flow_response.py` |
| `GetMarketFlowErrorBody` | `xinsider_com0/errors/get_market_flow_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_market_holders

- **Route**: `GET /api/v1/market/{condition_id}/holders`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_market_holders(condition_id: str, *, outcome: OutcomeGetMarketHoldersOrStr | None = OutcomeGetMarketHolders.ALL, min_grade: MinGradeVariantEjgovvOrStr | None = MinGradeVariantEjgovv.B, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `outcome` — query · `min_grade` — query · `limit` — query · `cursor` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketHoldersResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketHoldersResponse, GetMarketHoldersErrorBody]`
- **Error**: `GetMarketHoldersErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OutcomeGetMarketHoldersOrStr` | `xinsider_com0/models/enums/outcome_get_market_holders.py` |
| `MinGradeVariantEjgovvOrStr` | `xinsider_com0/models/enums/min_grade_variant_ejgovv.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketHoldersResponse` | `xinsider_com0/models/api_v1_market_holders_response.py` |
| `GetMarketHoldersErrorBody` | `xinsider_com0/errors/get_market_holders_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_market_intel

- **Route**: `GET /api/v1/market/{condition_id}/intel`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_market_intel(condition_id: str, *, timeframe: TimeframeOrStr | None = Timeframe._24H, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `timeframe` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketIntelResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketIntelResponse, GetMarketIntelErrorBody]`
- **Error**: `GetMarketIntelErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeframeOrStr` | `xinsider_com0/models/enums/timeframe.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketIntelResponse` | `xinsider_com0/models/api_v1_market_intel_response.py` |
| `GetMarketIntelErrorBody` | `xinsider_com0/errors/get_market_intel_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.get_market_snapshot

- **Route**: `GET /api/v1/market/{condition_id}/snapshot`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_market_snapshot(condition_id: str, *, expand: list[Expand0XinsiderComMarketsApiOrStr] | None = None, expand_query: list[ExpandGetMarketSnapshotOrStr] | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `condition_id`
- **Params**: `condition_id` — path · `expand` — query `expand[]` · `expand_query` — query `expand` · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketSnapshotResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketSnapshotResponse, GetMarketSnapshotErrorBody]`
- **Error**: `GetMarketSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand0XinsiderComMarketsApiOrStr` | `xinsider_com0/models/enums/expand0_xinsider_com_markets_api.py` |
| `ExpandGetMarketSnapshotOrStr` | `xinsider_com0/models/enums/expand_get_market_snapshot.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketSnapshotResponse` | `xinsider_com0/models/api_v1_market_snapshot_response.py` |
| `GetMarketSnapshotErrorBody` | `xinsider_com0/errors/get_market_snapshot_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.list_pre_game_side_observations

- **Route**: `GET /api/v1/sports/pre-game-side-observations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_pre_game_side_observations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPreGameSideObservationsErrorBody]`
- **Error**: `ListPreGameSideObservationsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 410, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPreGameSideObservationsErrorBody` | `xinsider_com0/errors/list_pre_game_side_observations_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.list_pre_game_sides

- **Route**: `GET /api/v1/sports/pre-game-sides`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_pre_game_sides(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPreGameSidesErrorBody]`
- **Error**: `ListPreGameSidesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 410, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListPreGameSidesErrorBody` | `xinsider_com0/errors/list_pre_game_sides_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.list_sharp_money_flows

- **Route**: `GET /api/v1/markets/sharp-money-flows`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_sharp_money_flows(*, timeframe: TimeframeOrStr | None = Timeframe._24H, limit: int | None = 20, cursor: str | None = None, category: str | None = None, platform: PlatformAllOrStr | None = PlatformAll.ALL, min_grade: MinGradeCOrStr | None = MinGradeC.B, direction: DirectionOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `timeframe` — query · `limit` — query · `cursor` — query · `category` — query · `platform` — query · `min_grade` — query · `direction` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketsSharpMoneyFlowsResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketsSharpMoneyFlowsResponse, ListSharpMoneyFlowsErrorBody]`
- **Error**: `ListSharpMoneyFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeframeOrStr` | `xinsider_com0/models/enums/timeframe.py` |
| `PlatformAllOrStr` | `xinsider_com0/models/enums/platform_all.py` |
| `MinGradeCOrStr` | `xinsider_com0/models/enums/min_grade_c.py` |
| `DirectionOrStr` | `xinsider_com0/models/enums/direction.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketsSharpMoneyFlowsResponse` | `xinsider_com0/models/api_v1_markets_sharp_money_flows_response.py` |
| `ListSharpMoneyFlowsErrorBody` | `xinsider_com0/errors/list_sharp_money_flows_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.list_smart_money_flows

- **Route**: `GET /api/v1/markets/smart-money-flows`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_smart_money_flows(*, timeframe: TimeframeOrStr | None = Timeframe._24H, limit: int | None = 20, cursor: str | None = None, category: str | None = None, platform: PlatformAllOrStr | None = PlatformAll.ALL, min_grade: MinGradeCOrStr | None = MinGradeC.B, direction: DirectionOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `timeframe` — query · `limit` — query · `cursor` — query · `category` — query · `platform` — query · `min_grade` — query · `direction` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1MarketsSmartMoneyFlowsResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketsSmartMoneyFlowsResponse, ListSmartMoneyFlowsErrorBody]`
- **Error**: `ListSmartMoneyFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeframeOrStr` | `xinsider_com0/models/enums/timeframe.py` |
| `PlatformAllOrStr` | `xinsider_com0/models/enums/platform_all.py` |
| `MinGradeCOrStr` | `xinsider_com0/models/enums/min_grade_c.py` |
| `DirectionOrStr` | `xinsider_com0/models/enums/direction.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketsSmartMoneyFlowsResponse` | `xinsider_com0/models/api_v1_markets_smart_money_flows_response.py` |
| `ListSmartMoneyFlowsErrorBody` | `xinsider_com0/errors/list_smart_money_flows_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.list_sports_edge_observations

- **Route**: `GET /api/v1/sports-edge-observations`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_sports_edge_observations(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSportsEdgeObservationsErrorBody]`
- **Error**: `ListSportsEdgeObservationsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 410, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSportsEdgeObservationsErrorBody` | `xinsider_com0/errors/list_sports_edge_observations_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.list_sports_edge_signals

- **Route**: `GET /api/v1/sports-edge-signals`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_sports_edge_signals(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSportsEdgeSignalsErrorBody]`
- **Error**: `ListSportsEdgeSignalsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 410, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSportsEdgeSignalsErrorBody` | `xinsider_com0/errors/list_sports_edge_signals_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.markets.search_markets

- **Route**: `GET /api/v1/markets/search`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def search_markets(q: str, *, limit: int | None = 20, cursor: str | None = None, status: StatusActiveAllOrStr | None = StatusActiveAll.ALL, category: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `q`
- **Params**: `q` — query · `limit` — query · `cursor` — query · `status` — query · `category` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1MarketsSearchResponse`
- **Returns (raw)**: `ApiResult[ApiV1MarketsSearchResponse, SearchMarketsErrorBody]`
- **Error**: `SearchMarketsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActiveAllOrStr` | `xinsider_com0/models/enums/status_active_all.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1MarketsSearchResponse` | `xinsider_com0/models/api_v1_markets_search_response.py` |
| `SearchMarketsErrorBody` | `xinsider_com0/errors/search_markets_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

