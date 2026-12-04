<!-- Generated file — do not edit; regenerated with the SDK. -->

# Reports — operations

Accessor: `client.reports` · Source: `xinsider_com0/apis/reports.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reports.get_daily_report_snapshot

- **Route**: `GET /api/v1/reports/daily`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_daily_report_snapshot(date: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `date`
- **Params**: `date` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1ReportsDailyResponse`
- **Returns (raw)**: `ApiResult[ApiV1ReportsDailyResponse, GetDailyReportSnapshotErrorBody]`
- **Error**: `GetDailyReportSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1ReportsDailyResponse` | `xinsider_com0/models/api_v1_reports_daily_response.py` |
| `GetDailyReportSnapshotErrorBody` | `xinsider_com0/errors/get_daily_report_snapshot_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.reports.get_monthly_report_snapshot

- **Route**: `GET /api/v1/reports/monthly`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_monthly_report_snapshot(month: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `month`
- **Params**: `month` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1ReportsMonthlyResponse`
- **Returns (raw)**: `ApiResult[ApiV1ReportsMonthlyResponse, GetMonthlyReportSnapshotErrorBody]`
- **Error**: `GetMonthlyReportSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1ReportsMonthlyResponse` | `xinsider_com0/models/api_v1_reports_monthly_response.py` |
| `GetMonthlyReportSnapshotErrorBody` | `xinsider_com0/errors/get_monthly_report_snapshot_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.reports.get_reports

- **Route**: `GET /api/v1/reports`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_reports(granularity: GranularityOrStr, period: str, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `granularity`, `period`
- **Params**: `granularity` — query · `period` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1ReportsResponse`
- **Returns (raw)**: `ApiResult[ApiV1ReportsResponse, GetReportsErrorBody]`
- **Error**: `GetReportsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GranularityOrStr` | `xinsider_com0/models/enums/granularity.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1ReportsResponse` | `xinsider_com0/models/api_v1_reports_response.py` |
| `GetReportsErrorBody` | `xinsider_com0/errors/get_reports_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.reports.get_weekly_report_snapshot

- **Route**: `GET /api/v1/reports/weekly`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_weekly_report_snapshot(*, from_: str | None = None, to: str | None = None, week: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `from_` — query `from` · `to` — query · `week` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1ReportsWeeklyResponse`
- **Returns (raw)**: `ApiResult[ApiV1ReportsWeeklyResponse, GetWeeklyReportSnapshotErrorBody]`
- **Error**: `GetWeeklyReportSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1ReportsWeeklyResponse` | `xinsider_com0/models/api_v1_reports_weekly_response.py` |
| `GetWeeklyReportSnapshotErrorBody` | `xinsider_com0/errors/get_weekly_report_snapshot_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

