# Webhooks

> Source: [parse_webhook_event](xinsider_com0/webhooks/events.py)

## Usage

```python
from xinsider_com0 import Unknown, WebhookRequest
from xinsider_com0.webhooks import parse_webhook_event

webhook_request = WebhookRequest(body=request_body, headers=request_headers)

payload = parse_webhook_event(webhook_request)

match payload:
    case Unknown():
        ...  # A body no payload model accepts: payload.root carries it
    case _:
        ...  # TODO: Handle 'payload' of type XinsiderCom0EventPayload
```

## Forward compatibility

The API names no event type, so the body's shape is the only signal: `parse_webhook_event` returns `XinsiderCom0EventPayload`: the body decoded as the first of `LargeTradeInsertedV2Request`, `LargeTradesInsertedRequest`, `WhaleTradesInsertedRequest`, `LiveSportsUpdatedRequest`, `TraderSyncedRequest`, `WhaleTraderSyncedRequest`, `LargePositionsUpdatedRequest`, `WalletGradeChangedRequest`, `SuspiciousTradeFlaggedRequest`, `InsiderRadarFlagRaisedRequest`, `SharpMoneyFlowDetectedRequest`, `SmartMoneyFlowDetectedRequest`, `ExportJobReadyRequest`, `ExportJobFailedRequest`, `ExportJobExpiredRequest`, `ExportJobCancelledRequest`, tried in that order, that accepts it, or an `Unknown` keeping the body as it arrived when none does. A new event whose body fits a known model parses as that model.

A body that is not JSON, or is `null`, is a `ValueError`.

<details>
<summary><code>large_trade_inserted_v2</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

One durable Polymarket large trade with a stable event ID and event-time trade facts. Filtered subscriptions receive matching trades without a follow-up feed request; replay uses GET /api/v1/events/feed/since with its own cursor.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[LargeTradeInsertedV2Request](xinsider_com0/models/large_trade_inserted_v2_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>large_trades_inserted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when new large trades are ingested. Successor spelling of whale_trades_inserted: the same event, delivered as `type: large_trades_inserted` to an endpoint that registered this name.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[LargeTradesInsertedRequest](xinsider_com0/models/large_trades_inserted_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>whale_trades_inserted</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when new large trades are ingested. Deprecated spelling of large_trades_inserted: until its sunset on 2027-02-01 (#29352), an endpoint registered under this name keeps receiving `type: whale_trades_inserted`; subscribe to large_trades_inserted instead.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[WhaleTradesInsertedRequest](xinsider_com0/models/whale_trades_inserted_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>live_sports_updated</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires on a bounded per-game pulse when a live game's scores, status, period or live/ended state moves. At most one delivery per game per 20 seconds; a live or ended transition is never coalesced away; the game clock alone never fires one.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[LiveSportsUpdatedRequest](xinsider_com0/models/live_sports_updated_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>trader_synced</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires after a tracked trader finishes syncing and has a fresh grade. Successor spelling of whale_trader_synced: the same event, delivered as `type: trader_synced` to an endpoint that registered this name.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[TraderSyncedRequest](xinsider_com0/models/trader_synced_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>whale_trader_synced</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires after a tracked trader finishes syncing and has a fresh grade. Deprecated spelling of trader_synced: until its sunset on 2027-02-01 (#29352), an endpoint registered under this name keeps receiving `type: whale_trader_synced`; subscribe to trader_synced instead.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[WhaleTraderSyncedRequest](xinsider_com0/models/whale_trader_synced_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>large_positions_updated</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when new large positions are detected or refreshed.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[LargePositionsUpdatedRequest](xinsider_com0/models/large_positions_updated_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>wallet_grade_changed</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when a wallet's grade transitions on a Pass-2 re-grade.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[WalletGradeChangedRequest](xinsider_com0/models/wallet_grade_changed_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>suspicious_trade_flagged</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires the first time a trade's suspicion score crosses the flag threshold. Successor spelling of insider_radar_flag_raised: the same event, delivered as `type: suspicious_trade_flagged` to an endpoint that registered this name.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[SuspiciousTradeFlaggedRequest](xinsider_com0/models/suspicious_trade_flagged_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>insider_radar_flag_raised</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires the first time a trade's suspicion score crosses the flag threshold. Deprecated spelling of suspicious_trade_flagged: until its sunset on 2027-02-01 (#29352), an endpoint registered under this name keeps receiving `type: insider_radar_flag_raised`; subscribe to suspicious_trade_flagged instead.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[InsiderRadarFlagRaisedRequest](xinsider_com0/models/insider_radar_flag_raised_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>sharp_money_flow_detected</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when ranked-trader net flow on a market crosses the sharp-money flow threshold (up or down). Successor spelling of smart_money_flow_detected: the same event, delivered as `type: sharp_money_flow_detected` to an endpoint that registered this name.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[SharpMoneyFlowDetectedRequest](xinsider_com0/models/sharp_money_flow_detected_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>smart_money_flow_detected</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when ranked-trader net flow on a market crosses the sharp-money flow threshold (up or down). Deprecated spelling of sharp_money_flow_detected: until its sunset on 2027-02-01 (#29352), an endpoint registered under this name keeps receiving `type: smart_money_flow_detected`; subscribe to sharp_money_flow_detected instead.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[SmartMoneyFlowDetectedRequest](xinsider_com0/models/smart_money_flow_detected_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>export_job_ready</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when an owner's asynchronous trader export is ready to download.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[ExportJobReadyRequest](xinsider_com0/models/export_job_ready_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>export_job_failed</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when an owner's asynchronous trader export reaches a terminal failed state.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[ExportJobFailedRequest](xinsider_com0/models/export_job_failed_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>export_job_expired</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when an owner's completed trader export reaches its retention boundary.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[ExportJobExpiredRequest](xinsider_com0/models/export_job_expired_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>export_job_cancelled</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fires when an owner's asynchronous trader export stops because its owner cancelled it.

</dd>
</dl>

### Payload

<dl>
<dd>

<code>[ExportJobCancelledRequest](xinsider_com0/models/export_job_cancelled_request.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

