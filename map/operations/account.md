<!-- Generated file — do not edit; regenerated with the SDK. -->

# Account — operations

Accessor: `client.account` · Source: `xinsider_com0/apis/account.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account.get_account_identity

- **Route**: `GET /api/v1/me`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_account_identity(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `AccountIdentity`
- **Returns (raw)**: `ApiResult[AccountIdentity, GetAccountIdentityErrorBody]`
- **Error**: `GetAccountIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 403, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `AccountIdentity` | `xinsider_com0/models/account_identity.py` |
| `GetAccountIdentityErrorBody` | `xinsider_com0/errors/get_account_identity_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

