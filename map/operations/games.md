<!-- Generated file — do not edit; regenerated with the SDK. -->

# Games — operations

Accessor: `client.games` · Source: `xinsider_com0/apis/games.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.games.get_game

- **Route**: `GET /api/v1/games/{event_slug}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_game(event_slug: str, *, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `event_slug`
- **Params**: `event_slug` — path · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1GamesResponseGetGame`
- **Returns (raw)**: `ApiResult[ApiV1GamesResponseGetGame, GetGameErrorBody]`
- **Error**: `GetGameErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1GamesResponseGetGame` | `xinsider_com0/models/api_v1_games_response_get_game.py` |
| `GetGameErrorBody` | `xinsider_com0/errors/get_game_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.games.list_games

- **Route**: `GET /api/v1/games`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_games(*, sport: str | None = None, league: str | None = None, status: Status0XinsiderComGamesApiOrStr | None = None, starts_after: RFC3339DateTime | None = None, starts_before: RFC3339DateTime | None = None, limit: int | None = 20, cursor: str | None = None, x_query_validation: XQueryValidationOrStr | None = None, if_none_match: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `sport` — query · `league` — query · `status` — query · `starts_after` — query · `starts_before` — query · `limit` — query · `cursor` — query · `x_query_validation` — header `X-Query-Validation` · `if_none_match` — header `If-None-Match`
- **Returns (parsed)**: `ApiV1GamesResponse`
- **Returns (raw)**: `ApiResult[ApiV1GamesResponse, ListGamesErrorBody]`
- **Error**: `ListGamesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Status0XinsiderComGamesApiOrStr` | `xinsider_com0/models/enums/status0_xinsider_com_games_api.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1GamesResponse` | `xinsider_com0/models/api_v1_games_response.py` |
| `ListGamesErrorBody` | `xinsider_com0/errors/list_games_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

