<!-- Generated file — do not edit; regenerated with the SDK. -->

# Mcp — operations

Accessor: `client.mcp` · Source: `xinsider_com0/apis/mcp.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.mcp.create_mcp_json_rpc_response

- **Route**: `POST /api/v1/mcp`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_mcp_json_rpc_response(body: ApiV1McpRequest | ApiV1McpRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, mcp_session_id: str | None = None, mcp_protocol_version: McpProtocolVersionOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `mcp_session_id` — header `Mcp-Session-Id` · `mcp_protocol_version` — header `MCP-Protocol-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiV1McpResponse`
- **Returns (raw)**: `ApiResult[ApiV1McpResponse, CreateMcpJsonRpcResponseErrorBody]`
- **Error**: `CreateMcpJsonRpcResponseErrorBody` — **Case A (typed)**
- **Error arms**: `McpJsonRpcError` [400] · `ApiError0XinsiderComMcpApi` [401, 402, 403, 429, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1McpRequest` | `xinsider_com0/models/api_v1_mcp_request.py` |
| `ApiV1McpRequestDict` | `xinsider_com0/models/api_v1_mcp_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `McpProtocolVersionOrStr` | `xinsider_com0/models/enums/mcp_protocol_version.py` |
| `ApiV1McpResponse` | `xinsider_com0/models/api_v1_mcp_response.py` |
| `CreateMcpJsonRpcResponseErrorBody` | `xinsider_com0/errors/create_mcp_json_rpc_response_error.py` |
| `McpJsonRpcError` | `xinsider_com0/models/mcp_json_rpc_error.py` |
| `ApiError0XinsiderComMcpApi` | `xinsider_com0/models/api_error0_xinsider_com_mcp_api.py` |

### client.mcp.open_mcp_event_stream

- **Route**: `GET /api/v1/mcp`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def open_mcp_event_stream(*, x_query_validation: XQueryValidationOrStr | None = None, mcp_session_id: str | None = None, mcp_protocol_version: McpProtocolVersionOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `mcp_session_id` — header `Mcp-Session-Id` · `mcp_protocol_version` — header `MCP-Protocol-Version`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OpenMcpEventStreamErrorBody]`
- **Error**: `OpenMcpEventStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ApiError0XinsiderComMcpApi` [401, 403, 429, 500] · `McpJsonRpcError` [405] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `McpProtocolVersionOrStr` | `xinsider_com0/models/enums/mcp_protocol_version.py` |
| `OpenMcpEventStreamErrorBody` | `xinsider_com0/errors/open_mcp_event_stream_error.py` |
| `ApiError0XinsiderComMcpApi` | `xinsider_com0/models/api_error0_xinsider_com_mcp_api.py` |
| `McpJsonRpcError` | `xinsider_com0/models/mcp_json_rpc_error.py` |

