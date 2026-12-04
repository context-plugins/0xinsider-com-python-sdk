<!-- Generated file — do not edit; regenerated with the SDK. -->

# Traders — operations

Accessor: `client.traders` · Source: `xinsider_com0/apis/traders.py` · 18 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.traders.batch_get_traders

- **Route**: `POST /api/v1/traders/batch`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def batch_get_traders(body: ApiV1TradersBatchRequest | ApiV1TradersBatchRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `body` — JSON body
- **Returns (parsed)**: `ApiV1TradersBatchResponse`
- **Returns (raw)**: `ApiResult[ApiV1TradersBatchResponse, BatchGetTradersErrorBody]`
- **Error**: `BatchGetTradersErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 413, 415, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1TradersBatchRequest` | `xinsider_com0/models/api_v1_traders_batch_request.py` |
| `ApiV1TradersBatchRequestDict` | `xinsider_com0/models/api_v1_traders_batch_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TradersBatchResponse` | `xinsider_com0/models/api_v1_traders_batch_response.py` |
| `BatchGetTradersErrorBody` | `xinsider_com0/errors/batch_get_traders_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.cancel_trader_export

- **Route**: `POST /api/v1/trader/{address}/export/cancel`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def cancel_trader_export(address: str, job_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`, `job_id`
- **Params**: `address` — path · `job_id` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `TraderExportJob`
- **Returns (raw)**: `ApiResult[TraderExportJob, CancelTraderExportErrorBody]`
- **Error**: `CancelTraderExportErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `TraderExportJob` | `xinsider_com0/models/trader_export_job.py` |
| `CancelTraderExportErrorBody` | `xinsider_com0/errors/cancel_trader_export_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.cancel_whale_dataset

- **Route**: `POST /api/v1/datasets/whale-trades/{job_id}/cancel`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def cancel_whale_dataset(job_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path
- **Returns (parsed)**: `WhaleDatasetJob`
- **Returns (raw)**: `ApiResult[WhaleDatasetJob, CancelWhaleDatasetErrorBody]`
- **Error**: `CancelWhaleDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WhaleDatasetJob` | `xinsider_com0/models/whale_dataset_job.py` |
| `CancelWhaleDatasetErrorBody` | `xinsider_com0/errors/cancel_whale_dataset_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.download_trader_export

- **Route**: `GET /api/v1/trader/{address}/export/download`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def download_trader_export(address: str, job_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`, `job_id`
- **Params**: `address` — path · `job_id` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DownloadTraderExportErrorBody]`
- **Error**: `DownloadTraderExportErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 410, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `DownloadTraderExportErrorBody` | `xinsider_com0/errors/download_trader_export_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.download_whale_dataset

- **Route**: `GET /api/v1/datasets/whale-trades/{job_id}/download`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def download_whale_dataset(job_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DownloadWhaleDatasetErrorBody]`
- **Error**: `DownloadWhaleDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 410, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DownloadWhaleDatasetErrorBody` | `xinsider_com0/errors/download_whale_dataset_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_position_timeline

- **Route**: `GET /api/v1/trader/{address}/position-timeline`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_position_timeline(address: str, condition_id: str, *, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`, `condition_id`
- **Params**: `address` — path · `condition_id` — query · `limit` — query · `cursor` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1TraderPositionTimelineResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderPositionTimelineResponse, GetPositionTimelineErrorBody]`
- **Error**: `GetPositionTimelineErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderPositionTimelineResponse` | `xinsider_com0/models/api_v1_trader_position_timeline_response.py` |
| `GetPositionTimelineErrorBody` | `xinsider_com0/errors/get_position_timeline_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_position_timeline_by_id

- **Route**: `GET /api/v1/traders/{trader}/position-timeline`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_position_timeline_by_id(trader: str, condition_id: str, *, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `trader`, `condition_id`
- **Params**: `trader` — path · `condition_id` — query · `limit` — query · `cursor` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1TradersPositionTimelineResponse`
- **Returns (raw)**: `ApiResult[ApiV1TradersPositionTimelineResponse, GetPositionTimelineByIdErrorBody]`
- **Error**: `GetPositionTimelineByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TradersPositionTimelineResponse` | `xinsider_com0/models/api_v1_traders_position_timeline_response.py` |
| `GetPositionTimelineByIdErrorBody` | `xinsider_com0/errors/get_position_timeline_by_id_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader

- **Route**: `GET /api/v1/trader/{address}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader(address: str, *, expand: list[Expand0XinsiderComTradersApiOrStr] | None = None, expand_query: list[ExpandVariantKiupkcOrStr] | None = None, max_age_s: int | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `expand` — query `expand[]` · `expand_query` — query `expand` · `max_age_s` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1TraderResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderResponse, GetTraderErrorBody]`
- **Error**: `GetTraderErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Expand0XinsiderComTradersApiOrStr` | `xinsider_com0/models/enums/expand0_xinsider_com_traders_api.py` |
| `ExpandVariantKiupkcOrStr` | `xinsider_com0/models/enums/expand_variant_kiupkc.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderResponse` | `xinsider_com0/models/api_v1_trader_response.py` |
| `GetTraderErrorBody` | `xinsider_com0/errors/get_trader_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_category_records

- **Route**: `GET /api/v1/trader/{address}/categories`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_category_records(address: str, *, category: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `category` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1TraderCategoriesResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderCategoriesResponse, GetTraderCategoryRecordsErrorBody]`
- **Error**: `GetTraderCategoryRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderCategoriesResponse` | `xinsider_com0/models/api_v1_trader_categories_response.py` |
| `GetTraderCategoryRecordsErrorBody` | `xinsider_com0/errors/get_trader_category_records_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_context

- **Route**: `GET /api/v1/trader/{address}/context`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_context(address: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1TraderContextResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderContextResponse, GetTraderContextErrorBody]`
- **Error**: `GetTraderContextErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderContextResponse` | `xinsider_com0/models/api_v1_trader_context_response.py` |
| `GetTraderContextErrorBody` | `xinsider_com0/errors/get_trader_context_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_context_markdown

- **Route**: `GET /api/v1/trader/{address}/context.md`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_context_markdown(address: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, GetTraderContextMarkdownErrorBody]`
- **Error**: `GetTraderContextMarkdownErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `GetTraderContextMarkdownErrorBody` | `xinsider_com0/errors/get_trader_context_markdown_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_export_snapshot

- **Route**: `GET /api/v1/trader/{address}/export`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_export_snapshot(address: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1TraderExportResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderExportResponse, GetTraderExportSnapshotErrorBody]`
- **Error**: `GetTraderExportSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderExportResponse` | `xinsider_com0/models/api_v1_trader_export_response.py` |
| `GetTraderExportSnapshotErrorBody` | `xinsider_com0/errors/get_trader_export_snapshot_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_export_status

- **Route**: `GET /api/v1/trader/{address}/export/status`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_export_status(address: str, job_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`, `job_id`
- **Params**: `address` — path · `job_id` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `TraderExportJob`
- **Returns (raw)**: `ApiResult[TraderExportJob, GetTraderExportStatusErrorBody]`
- **Error**: `GetTraderExportStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `TraderExportJob` | `xinsider_com0/models/trader_export_job.py` |
| `GetTraderExportStatusErrorBody` | `xinsider_com0/errors/get_trader_export_status_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_grade_at

- **Route**: `GET /api/v1/trader/{address}/grade-at`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_grade_at(address: str, as_of: RFC3339DateTime, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`, `as_of`
- **Params**: `address` — path · `as_of` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1TraderGradeAtResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderGradeAtResponse, GetTraderGradeAtErrorBody]`
- **Error**: `GetTraderGradeAtErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderGradeAtResponse` | `xinsider_com0/models/api_v1_trader_grade_at_response.py` |
| `GetTraderGradeAtErrorBody` | `xinsider_com0/errors/get_trader_grade_at_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_trader_pnl

- **Route**: `GET /api/v1/trader/{address}/pnl`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_trader_pnl(address: str, *, from_: str | None = None, to: str | None = None, sections: list[SectionOrStr] | None = None, sections_query: list[SectionsOrStr] | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `from_` — query `from` · `to` — query · `sections` — query · `sections_query` — query `sections[]` · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1TraderPnlResponse`
- **Returns (raw)**: `ApiResult[ApiV1TraderPnlResponse, GetTraderPnlErrorBody]`
- **Error**: `GetTraderPnlErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SectionOrStr` | `xinsider_com0/models/enums/section.py` |
| `SectionsOrStr` | `xinsider_com0/models/enums/sections.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1TraderPnlResponse` | `xinsider_com0/models/api_v1_trader_pnl_response.py` |
| `GetTraderPnlErrorBody` | `xinsider_com0/errors/get_trader_pnl_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.get_whale_dataset_status

- **Route**: `GET /api/v1/datasets/whale-trades/{job_id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_whale_dataset_status(job_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `job_id`
- **Params**: `job_id` — path
- **Returns (parsed)**: `WhaleDatasetJob`
- **Returns (raw)**: `ApiResult[WhaleDatasetJob, GetWhaleDatasetStatusErrorBody]`
- **Error**: `GetWhaleDatasetStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WhaleDatasetJob` | `xinsider_com0/models/whale_dataset_job.py` |
| `GetWhaleDatasetStatusErrorBody` | `xinsider_com0/errors/get_whale_dataset_status_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.submit_trader_export

- **Route**: `POST /api/v1/trader/{address}/export`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def submit_trader_export(address: str, *, format_: FormatOrStr | None = Format.JSON, fresh: bool | None = False, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `format_` — query `format` · `fresh` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `TraderExportJob`
- **Returns (raw)**: `ApiResult[TraderExportJob, SubmitTraderExportErrorBody]`
- **Error**: `SubmitTraderExportErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `xinsider_com0/models/enums/format.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `TraderExportJob` | `xinsider_com0/models/trader_export_job.py` |
| `SubmitTraderExportErrorBody` | `xinsider_com0/errors/submit_trader_export_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.traders.submit_whale_dataset

- **Route**: `POST /api/v1/datasets/whale-trades`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def submit_whale_dataset(body: ApiV1DatasetsWhaleTradesRequest | ApiV1DatasetsWhaleTradesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `WhaleDatasetJob`
- **Returns (raw)**: `ApiResult[WhaleDatasetJob, SubmitWhaleDatasetErrorBody]`
- **Error**: `SubmitWhaleDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1DatasetsWhaleTradesRequest` | `xinsider_com0/models/api_v1_datasets_whale_trades_request.py` |
| `ApiV1DatasetsWhaleTradesRequestDict` | `xinsider_com0/models/api_v1_datasets_whale_trades_request.py` |
| `WhaleDatasetJob` | `xinsider_com0/models/whale_dataset_job.py` |
| `SubmitWhaleDatasetErrorBody` | `xinsider_com0/errors/submit_whale_dataset_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

