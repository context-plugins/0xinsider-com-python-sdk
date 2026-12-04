<!-- Generated file — do not edit; regenerated with the SDK. -->

# Leaderboard — operations

Accessor: `client.leaderboard` · Source: `xinsider_com0/apis/leaderboard.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.leaderboard.list_leaderboard

- **Route**: `GET /api/v1/leaderboard`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_leaderboard(*, limit: int | None = 20, cursor: str | None = None, category: str | None = None, strategy: StrategyOrStr | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `category` — query · `strategy` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1LeaderboardResponse`
- **Returns (raw)**: `ApiResult[ApiV1LeaderboardResponse, ListLeaderboardErrorBody]`
- **Error**: `ListLeaderboardErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StrategyOrStr` | `xinsider_com0/models/enums/strategy.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1LeaderboardResponse` | `xinsider_com0/models/api_v1_leaderboard_response.py` |
| `ListLeaderboardErrorBody` | `xinsider_com0/errors/list_leaderboard_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.leaderboard.list_trending_wallets

- **Route**: `GET /api/v1/leaderboard/trending`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_trending_wallets(*, limit: int | None = 20, cursor: str | None = None, window: Window0XinsiderComLeaderboardApiOrStr | None = Window0XinsiderComLeaderboardApi._7D, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `cursor` — query · `window` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1LeaderboardTrendingResponse`
- **Returns (raw)**: `ApiResult[ApiV1LeaderboardTrendingResponse, ListTrendingWalletsErrorBody]`
- **Error**: `ListTrendingWalletsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Window0XinsiderComLeaderboardApiOrStr` | `xinsider_com0/models/enums/window0_xinsider_com_leaderboard_api.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1LeaderboardTrendingResponse` | `xinsider_com0/models/api_v1_leaderboard_trending_response.py` |
| `ListTrendingWalletsErrorBody` | `xinsider_com0/errors/list_trending_wallets_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

