<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `xinsider_com0/apis/webhooks_api.py` · 15 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.activate_webhook_secret

- **Route**: `POST /api/v1/webhooks/{id}/rotate-secret/activate`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def activate_webhook_secret(id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `ApiV1WebhooksRotateSecretActivateResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksRotateSecretActivateResponse, ActivateWebhookSecretErrorBody]`
- **Error**: `ActivateWebhookSecretErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1WebhooksRotateSecretActivateResponse` | `xinsider_com0/models/api_v1_webhooks_rotate_secret_activate_response.py` |
| `ActivateWebhookSecretErrorBody` | `xinsider_com0/errors/activate_webhook_secret_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.create_webhook

- **Route**: `POST /api/v1/webhooks`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_webhook(body: CreateWebhookRequest | CreateWebhookRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_query_validation` — header `X-Query-Validation` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `ApiV1WebhooksResponseWithoutHasMore`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksResponseWithoutHasMore, CreateWebhookErrorBody]`
- **Error**: `CreateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 409, 413, 415, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateWebhookRequest` | `xinsider_com0/models/create_webhook_request.py` |
| `CreateWebhookRequestDict` | `xinsider_com0/models/create_webhook_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksResponseWithoutHasMore` | `xinsider_com0/models/api_v1_webhooks_response_without_has_more.py` |
| `CreateWebhookErrorBody` | `xinsider_com0/errors/create_webhook_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.create_webhook_verification_attempt

- **Route**: `POST /api/v1/webhooks/{id}/verification-attempts`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def create_webhook_verification_attempt(id_: int, body: CreateWebhookVerificationAttemptRequest | CreateWebhookVerificationAttemptRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `ApiV1WebhooksVerificationAttemptsResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksVerificationAttemptsResponse, CreateWebhookVerificationAttemptErrorBody]`
- **Error**: `CreateWebhookVerificationAttemptErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 413, 415, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateWebhookVerificationAttemptRequest` | `xinsider_com0/models/create_webhook_verification_attempt_request.py` |
| `CreateWebhookVerificationAttemptRequestDict` | `xinsider_com0/models/create_webhook_verification_attempt_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksVerificationAttemptsResponse` | `xinsider_com0/models/api_v1_webhooks_verification_attempts_response.py` |
| `CreateWebhookVerificationAttemptErrorBody` | `xinsider_com0/errors/create_webhook_verification_attempt_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.delete_webhook

- **Route**: `DELETE /api/v1/webhooks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def delete_webhook(id_: int, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `ApiV1WebhooksResponseWithoutHasMore`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksResponseWithoutHasMore, DeleteWebhookErrorBody]`
- **Error**: `DeleteWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksResponseWithoutHasMore` | `xinsider_com0/models/api_v1_webhooks_response_without_has_more.py` |
| `DeleteWebhookErrorBody` | `xinsider_com0/errors/delete_webhook_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.get_webhook

- **Route**: `GET /api/v1/webhooks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_webhook(id_: int, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1WebhooksResponseWithoutHasMore`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksResponseWithoutHasMore, GetWebhookErrorBody]`
- **Error**: `GetWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksResponseWithoutHasMore` | `xinsider_com0/models/api_v1_webhooks_response_without_has_more.py` |
| `GetWebhookErrorBody` | `xinsider_com0/errors/get_webhook_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.get_webhook_verification_attempt

- **Route**: `GET /api/v1/webhooks/{id}/verification-attempts/{attempt_id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def get_webhook_verification_attempt(id_: int, attempt_id: UUID, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `attempt_id`
- **Params**: `id_` — path `id` · `attempt_id` — path · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1WebhooksVerificationAttemptsResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksVerificationAttemptsResponse, GetWebhookVerificationAttemptErrorBody]`
- **Error**: `GetWebhookVerificationAttemptErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 413, 415, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksVerificationAttemptsResponse` | `xinsider_com0/models/api_v1_webhooks_verification_attempts_response.py` |
| `GetWebhookVerificationAttemptErrorBody` | `xinsider_com0/errors/get_webhook_verification_attempt_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.list_webhook_deliveries

- **Route**: `GET /api/v1/webhooks/{id}/deliveries`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_webhook_deliveries(id_: int, *, cursor: str | None = None, limit: int | None = 20, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `cursor` — query · `limit` — query · `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1WebhooksDeliveriesResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksDeliveriesResponse, ListWebhookDeliveriesErrorBody]`
- **Error**: `ListWebhookDeliveriesErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksDeliveriesResponse` | `xinsider_com0/models/api_v1_webhooks_deliveries_response.py` |
| `ListWebhookDeliveriesErrorBody` | `xinsider_com0/errors/list_webhook_deliveries_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.list_webhook_events

- **Route**: `GET /api/v1/webhooks/events`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_webhook_events(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1WebhooksEventsResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksEventsResponse, ListWebhookEventsErrorBody]`
- **Error**: `ListWebhookEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksEventsResponse` | `xinsider_com0/models/api_v1_webhooks_events_response.py` |
| `ListWebhookEventsErrorBody` | `xinsider_com0/errors/list_webhook_events_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.list_webhooks

- **Route**: `GET /api/v1/webhooks`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def list_webhooks(*, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_query_validation` — header `X-Query-Validation`
- **Returns (parsed)**: `ApiV1WebhooksResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksResponse, ListWebhooksErrorBody]`
- **Error**: `ListWebhooksErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 408, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksResponse` | `xinsider_com0/models/api_v1_webhooks_response.py` |
| `ListWebhooksErrorBody` | `xinsider_com0/errors/list_webhooks_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.prepare_webhook_secret

- **Route**: `POST /api/v1/webhooks/{id}/rotate-secret/prepare`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def prepare_webhook_secret(id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `ApiV1WebhooksRotateSecretPrepareResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksRotateSecretPrepareResponse, PrepareWebhookSecretErrorBody]`
- **Error**: `PrepareWebhookSecretErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1WebhooksRotateSecretPrepareResponse` | `xinsider_com0/models/api_v1_webhooks_rotate_secret_prepare_response.py` |
| `PrepareWebhookSecretErrorBody` | `xinsider_com0/errors/prepare_webhook_secret_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.redeliver_webhook_delivery

- **Route**: `POST /api/v1/webhooks/{id}/deliveries/{delivery_id}/redeliver`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def redeliver_webhook_delivery(id_: int, delivery_id: int, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `delivery_id`
- **Params**: `id_` — path `id` · `delivery_id` — path · `x_query_validation` — header `X-Query-Validation` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `ApiV1WebhooksDeliveriesRedeliverResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksDeliveriesRedeliverResponse, RedeliverWebhookDeliveryErrorBody]`
- **Error**: `RedeliverWebhookDeliveryErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksDeliveriesRedeliverResponse` | `xinsider_com0/models/api_v1_webhooks_deliveries_redeliver_response.py` |
| `RedeliverWebhookDeliveryErrorBody` | `xinsider_com0/errors/redeliver_webhook_delivery_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.retire_webhook_secret

- **Route**: `POST /api/v1/webhooks/{id}/rotate-secret/retire`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def retire_webhook_secret(id_: int, *, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `ApiV1WebhooksRotateSecretRetireResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksRotateSecretRetireResponse, RetireWebhookSecretErrorBody]`
- **Error**: `RetireWebhookSecretErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiV1WebhooksRotateSecretRetireResponse` | `xinsider_com0/models/api_v1_webhooks_rotate_secret_retire_response.py` |
| `RetireWebhookSecretErrorBody` | `xinsider_com0/errors/retire_webhook_secret_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.rotate_webhook_secret

- **Route**: `POST /api/v1/webhooks/{id}/rotate-secret`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def rotate_webhook_secret(id_: int, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `idempotency_key` — header `Idempotency-Key`
- **Returns (parsed)**: `ApiV1WebhooksRotateSecretResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksRotateSecretResponse, RotateWebhookSecretErrorBody]`
- **Error**: `RotateWebhookSecretErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksRotateSecretResponse` | `xinsider_com0/models/api_v1_webhooks_rotate_secret_response.py` |
| `RotateWebhookSecretErrorBody` | `xinsider_com0/errors/rotate_webhook_secret_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.update_webhook

- **Route**: `PATCH /api/v1/webhooks/{id}`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def update_webhook(id_: int, body: UpdateWebhookRequest | UpdateWebhookRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, idempotency_key: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `idempotency_key` — header `Idempotency-Key` · `body` — JSON body
- **Returns (parsed)**: `ApiV1WebhooksResponseWithoutHasMore`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksResponseWithoutHasMore, UpdateWebhookErrorBody]`
- **Error**: `UpdateWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 409, 413, 415, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateWebhookRequest` | `xinsider_com0/models/update_webhook_request.py` |
| `UpdateWebhookRequestDict` | `xinsider_com0/models/update_webhook_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksResponseWithoutHasMore` | `xinsider_com0/models/api_v1_webhooks_response_without_has_more.py` |
| `UpdateWebhookErrorBody` | `xinsider_com0/errors/update_webhook_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

### client.webhooks_api.verify_webhook

- **Route**: `POST /api/v1/webhooks/{id}/verify`
- **Auth**: `bearer_auth` OR `oauth2`
- **Server**: `default`
- **Signature**: `def verify_webhook(id_: int, body: VerifyWebhookRequest | VerifyWebhookRequestDict, *, x_query_validation: XQueryValidationOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `x_query_validation` — header `X-Query-Validation` · `body` — JSON body
- **Returns (parsed)**: `ApiV1WebhooksVerifyResponse`
- **Returns (raw)**: `ApiResult[ApiV1WebhooksVerifyResponse, VerifyWebhookErrorBody]`
- **Error**: `VerifyWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `ApiErrorModel` [400, 401, 402, 403, 404, 408, 413, 415, 422, 423, 429, 500, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VerifyWebhookRequest` | `xinsider_com0/models/verify_webhook_request.py` |
| `VerifyWebhookRequestDict` | `xinsider_com0/models/verify_webhook_request.py` |
| `XQueryValidationOrStr` | `xinsider_com0/models/enums/x_query_validation.py` |
| `ApiV1WebhooksVerifyResponse` | `xinsider_com0/models/api_v1_webhooks_verify_response.py` |
| `VerifyWebhookErrorBody` | `xinsider_com0/errors/verify_webhook_error.py` |
| `ApiErrorModel` | `xinsider_com0/models/api_error_model.py` |

