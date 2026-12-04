<!-- Generated file — do not edit; regenerated with the SDK. -->

# Onboarding — operations

Accessor: `client.onboarding` · Source: `xinsider_com0/apis/onboarding.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.onboarding.register_agent

- **Route**: `POST /api/v1/agents/register`
- **Server**: `default`
- **Signature**: `def register_agent(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1AgentsRegisterResponse`
- **Returns (raw)**: `ApiResult[ApiV1AgentsRegisterResponse, RegisterAgentErrorBody]`
- **Error**: `RegisterAgentErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [408, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1AgentsRegisterResponse` | `xinsider_com0/models/api_v1_agents_register_response.py` |
| `RegisterAgentErrorBody` | `xinsider_com0/errors/register_agent_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

