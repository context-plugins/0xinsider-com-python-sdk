from . import enums, unions
from .account_identity import AccountIdentity, AccountIdentityDict
from .agent_registration import AgentRegistration, AgentRegistrationDict
from .all import All, AllDict
from .anchor import Anchor, AnchorDict
from .api_discovery import ApiDiscovery, ApiDiscoveryDict
from .api_error0_xinsider_com_mcp_api import ApiError0XinsiderComMcpApi, ApiError0XinsiderComMcpApiDict
from .api_error_body import ApiErrorBody, ApiErrorBodyDict
from .api_error_body0_xinsider_com_traders_api import (
    ApiErrorBody0XinsiderComTradersApi,
    ApiErrorBody0XinsiderComTradersApiDict,
)
from .api_error_error import ApiErrorError, ApiErrorErrorDict
from .api_error_error0_xinsider_com_mcp_api import ApiErrorError0XinsiderComMcpApi, ApiErrorError0XinsiderComMcpApiDict
from .api_error_model import ApiErrorModel, ApiErrorModelDict
from .api_v1_agents_register_response import ApiV1AgentsRegisterResponse, ApiV1AgentsRegisterResponseDict
from .api_v1_content_search_response import ApiV1ContentSearchResponse, ApiV1ContentSearchResponseDict
from .api_v1_coverage_response import ApiV1CoverageResponse, ApiV1CoverageResponseDict
from .api_v1_datasets_whale_trades_request import ApiV1DatasetsWhaleTradesRequest, ApiV1DatasetsWhaleTradesRequestDict
from .api_v1_events_feed_since_response import ApiV1EventsFeedSinceResponse, ApiV1EventsFeedSinceResponseDict
from .api_v1_games_response import ApiV1GamesResponse, ApiV1GamesResponseDict
from .api_v1_games_response_get_game import ApiV1GamesResponseGetGame, ApiV1GamesResponseGetGameDict
from .api_v1_health_response import ApiV1HealthResponse, ApiV1HealthResponseDict
from .api_v1_insider_radar_response import ApiV1InsiderRadarResponse, ApiV1InsiderRadarResponseDict
from .api_v1_insider_radar_response_get_insider_radar_flag import (
    ApiV1InsiderRadarResponseGetInsiderRadarFlag,
    ApiV1InsiderRadarResponseGetInsiderRadarFlagDict,
)
from .api_v1_large_positions_response import ApiV1LargePositionsResponse, ApiV1LargePositionsResponseDict
from .api_v1_large_trades_counterparties_executions_makers_response import (
    ApiV1LargeTradesCounterpartiesExecutionsMakersResponse,
    ApiV1LargeTradesCounterpartiesExecutionsMakersResponseDict,
)
from .api_v1_large_trades_counterparties_executions_response import (
    ApiV1LargeTradesCounterpartiesExecutionsResponse,
    ApiV1LargeTradesCounterpartiesExecutionsResponseDict,
)
from .api_v1_large_trades_history_response import ApiV1LargeTradesHistoryResponse, ApiV1LargeTradesHistoryResponseDict
from .api_v1_large_trades_response import ApiV1LargeTradesResponse, ApiV1LargeTradesResponseDict
from .api_v1_large_trades_response_get_large_trade import (
    ApiV1LargeTradesResponseGetLargeTrade,
    ApiV1LargeTradesResponseGetLargeTradeDict,
)
from .api_v1_leaderboard_response import ApiV1LeaderboardResponse, ApiV1LeaderboardResponseDict
from .api_v1_leaderboard_trending_response import ApiV1LeaderboardTrendingResponse, ApiV1LeaderboardTrendingResponseDict
from .api_v1_market_candles_response import ApiV1MarketCandlesResponse, ApiV1MarketCandlesResponseDict
from .api_v1_market_flow_response import ApiV1MarketFlowResponse, ApiV1MarketFlowResponseDict
from .api_v1_market_holders_response import ApiV1MarketHoldersResponse, ApiV1MarketHoldersResponseDict
from .api_v1_market_intel_response import ApiV1MarketIntelResponse, ApiV1MarketIntelResponseDict
from .api_v1_market_snapshot_response import ApiV1MarketSnapshotResponse, ApiV1MarketSnapshotResponseDict
from .api_v1_markets_explore_response import ApiV1MarketsExploreResponse, ApiV1MarketsExploreResponseDict
from .api_v1_markets_flow_batch_request import ApiV1MarketsFlowBatchRequest, ApiV1MarketsFlowBatchRequestDict
from .api_v1_markets_flow_batch_response import ApiV1MarketsFlowBatchResponse, ApiV1MarketsFlowBatchResponseDict
from .api_v1_markets_intel_batch_request import ApiV1MarketsIntelBatchRequest, ApiV1MarketsIntelBatchRequestDict
from .api_v1_markets_intel_batch_response import ApiV1MarketsIntelBatchResponse, ApiV1MarketsIntelBatchResponseDict
from .api_v1_markets_search_response import ApiV1MarketsSearchResponse, ApiV1MarketsSearchResponseDict
from .api_v1_markets_sharp_money_flows_response import (
    ApiV1MarketsSharpMoneyFlowsResponse,
    ApiV1MarketsSharpMoneyFlowsResponseDict,
)
from .api_v1_markets_smart_money_flows_response import (
    ApiV1MarketsSmartMoneyFlowsResponse,
    ApiV1MarketsSmartMoneyFlowsResponseDict,
)
from .api_v1_mcp_request import ApiV1McpRequest, ApiV1McpRequestDict
from .api_v1_mcp_response import ApiV1McpResponse, ApiV1McpResponseDict
from .api_v1_pick_of_the_day_archive_response import (
    ApiV1PickOfTheDayArchiveResponse,
    ApiV1PickOfTheDayArchiveResponseDict,
)
from .api_v1_pick_of_the_day_ledger_response import ApiV1PickOfTheDayLedgerResponse, ApiV1PickOfTheDayLedgerResponseDict
from .api_v1_pick_of_the_day_ledger_response_get_pick_of_the_day_ledger_entry import (
    ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry,
    ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntryDict,
)
from .api_v1_pick_of_the_day_response import ApiV1PickOfTheDayResponse, ApiV1PickOfTheDayResponseDict
from .api_v1_platforms_response import ApiV1PlatformsResponse, ApiV1PlatformsResponseDict
from .api_v1_positions_response import ApiV1PositionsResponse, ApiV1PositionsResponseDict
from .api_v1_reports_daily_response import ApiV1ReportsDailyResponse, ApiV1ReportsDailyResponseDict
from .api_v1_reports_monthly_response import ApiV1ReportsMonthlyResponse, ApiV1ReportsMonthlyResponseDict
from .api_v1_reports_response import ApiV1ReportsResponse, ApiV1ReportsResponseDict
from .api_v1_reports_weekly_response import ApiV1ReportsWeeklyResponse, ApiV1ReportsWeeklyResponseDict
from .api_v1_response import ApiV1Response, ApiV1ResponseDict
from .api_v1_suspicious_trades_response import ApiV1SuspiciousTradesResponse, ApiV1SuspiciousTradesResponseDict
from .api_v1_suspicious_trades_response_get_suspicious_trade import (
    ApiV1SuspiciousTradesResponseGetSuspiciousTrade,
    ApiV1SuspiciousTradesResponseGetSuspiciousTradeDict,
)
from .api_v1_trader_categories_response import ApiV1TraderCategoriesResponse, ApiV1TraderCategoriesResponseDict
from .api_v1_trader_context_response import ApiV1TraderContextResponse, ApiV1TraderContextResponseDict
from .api_v1_trader_export_response import ApiV1TraderExportResponse, ApiV1TraderExportResponseDict
from .api_v1_trader_grade_at_response import ApiV1TraderGradeAtResponse, ApiV1TraderGradeAtResponseDict
from .api_v1_trader_pnl_response import ApiV1TraderPnlResponse, ApiV1TraderPnlResponseDict
from .api_v1_trader_position_timeline_response import (
    ApiV1TraderPositionTimelineResponse,
    ApiV1TraderPositionTimelineResponseDict,
)
from .api_v1_trader_response import ApiV1TraderResponse, ApiV1TraderResponseDict
from .api_v1_traders_batch_request import ApiV1TradersBatchRequest, ApiV1TradersBatchRequestDict
from .api_v1_traders_batch_response import ApiV1TradersBatchResponse, ApiV1TradersBatchResponseDict
from .api_v1_traders_position_timeline_response import (
    ApiV1TradersPositionTimelineResponse,
    ApiV1TradersPositionTimelineResponseDict,
)
from .api_v1_webhooks_deliveries_redeliver_response import (
    ApiV1WebhooksDeliveriesRedeliverResponse,
    ApiV1WebhooksDeliveriesRedeliverResponseDict,
)
from .api_v1_webhooks_deliveries_response import ApiV1WebhooksDeliveriesResponse, ApiV1WebhooksDeliveriesResponseDict
from .api_v1_webhooks_events_response import ApiV1WebhooksEventsResponse, ApiV1WebhooksEventsResponseDict
from .api_v1_webhooks_response import ApiV1WebhooksResponse, ApiV1WebhooksResponseDict
from .api_v1_webhooks_response_without_has_more import (
    ApiV1WebhooksResponseWithoutHasMore,
    ApiV1WebhooksResponseWithoutHasMoreDict,
)
from .api_v1_webhooks_rotate_secret_activate_response import (
    ApiV1WebhooksRotateSecretActivateResponse,
    ApiV1WebhooksRotateSecretActivateResponseDict,
)
from .api_v1_webhooks_rotate_secret_prepare_response import (
    ApiV1WebhooksRotateSecretPrepareResponse,
    ApiV1WebhooksRotateSecretPrepareResponseDict,
)
from .api_v1_webhooks_rotate_secret_response import (
    ApiV1WebhooksRotateSecretResponse,
    ApiV1WebhooksRotateSecretResponseDict,
)
from .api_v1_webhooks_rotate_secret_retire_response import (
    ApiV1WebhooksRotateSecretRetireResponse,
    ApiV1WebhooksRotateSecretRetireResponseDict,
)
from .api_v1_webhooks_verification_attempts_response import (
    ApiV1WebhooksVerificationAttemptsResponse,
    ApiV1WebhooksVerificationAttemptsResponseDict,
)
from .api_v1_webhooks_verify_response import ApiV1WebhooksVerifyResponse, ApiV1WebhooksVerifyResponseDict
from .api_v1_whale_trades_counterparties_executions_makers_response import (
    ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse,
    ApiV1WhaleTradesCounterpartiesExecutionsMakersResponseDict,
)
from .api_v1_whale_trades_counterparties_executions_response import (
    ApiV1WhaleTradesCounterpartiesExecutionsResponse,
    ApiV1WhaleTradesCounterpartiesExecutionsResponseDict,
)
from .api_v1_whale_trades_history_response import ApiV1WhaleTradesHistoryResponse, ApiV1WhaleTradesHistoryResponseDict
from .api_v1_whale_trades_response import ApiV1WhaleTradesResponse, ApiV1WhaleTradesResponseDict
from .api_v1_whale_trades_response_get_whale_trade import (
    ApiV1WhaleTradesResponseGetWhaleTrade,
    ApiV1WhaleTradesResponseGetWhaleTradeDict,
)
from .artifact import Artifact, ArtifactDict
from .artifact_data import ArtifactData, ArtifactDataDict
from .background_jobs import BackgroundJobs, BackgroundJobsDict
from .batch_market_flow_item import BatchMarketFlowItem, BatchMarketFlowItemDict
from .batch_rate_limit_meta import BatchRateLimitMeta, BatchRateLimitMetaDict
from .batch_response_meta import BatchResponseMeta, BatchResponseMetaDict
from .batch_trader_item import BatchTraderItem, BatchTraderItemDict
from .candle import Candle, CandleDict
from .category_skill_model_readiness import CategorySkillModelReadiness, CategorySkillModelReadinessDict
from .category_skill_status_counts import CategorySkillStatusCounts, CategorySkillStatusCountsDict
from .category_skill_v2 import CategorySkillV2, CategorySkillV2Dict
from .category_win_record import CategoryWinRecord, CategoryWinRecordDict
from .category_win_record0_xinsider_com_pick_of_the_day_api import (
    CategoryWinRecord0XinsiderComPickOfTheDayApi,
    CategoryWinRecord0XinsiderComPickOfTheDayApiDict,
)
from .combo import Combo, ComboDict
from .combo_coverage import ComboCoverage, ComboCoverageDict
from .combo_coverage_cursor import ComboCoverageCursor, ComboCoverageCursorDict
from .combo_detail import ComboDetail, ComboDetailDict
from .combo_fill import ComboFill, ComboFillDict
from .combo_fills_response import ComboFillsResponse, ComboFillsResponseDict
from .combo_leg import ComboLeg, ComboLegDict
from .combo_leg_market import ComboLegMarket, ComboLegMarketDict
from .combo_lifecycle_stats import ComboLifecycleStats, ComboLifecycleStatsDict
from .combo_live_count import ComboLiveCount, ComboLiveCountDict
from .combo_response import ComboResponse, ComboResponseDict
from .combo_totals import ComboTotals, ComboTotalsDict
from .combo_window_stats import ComboWindowStats, ComboWindowStatsDict
from .combos_summary import CombosSummary, CombosSummaryDict
from .combos_summary_response import CombosSummaryResponse, CombosSummaryResponseDict
from .completeness import Completeness, CompletenessDict
from .completeness0_xinsider_com_large_trades_api import (
    Completeness0XinsiderComLargeTradesApi,
    Completeness0XinsiderComLargeTradesApiDict,
)
from .content_search_result import ContentSearchResult, ContentSearchResultDict
from .counterparty_analysis import CounterpartyAnalysis, CounterpartyAnalysisDict
from .counterparty_execution import CounterpartyExecution, CounterpartyExecutionDict
from .counterparty_maker_page import CounterpartyMakerPage, CounterpartyMakerPageDict
from .counterparty_match_breakdown import CounterpartyMatchBreakdown, CounterpartyMatchBreakdownDict
from .counterparty_participant import CounterpartyParticipant, CounterpartyParticipantDict
from .create_webhook_request import CreateWebhookRequest, CreateWebhookRequestDict
from .create_webhook_verification_attempt_request import (
    CreateWebhookVerificationAttemptRequest,
    CreateWebhookVerificationAttemptRequestDict,
)
from .d7 import D7, D7Dict
from .daily_pnl_series import DailyPnlSeries, DailyPnlSeriesDict
from .daily_usage import DailyUsage, DailyUsageDict
from .data import Data, DataDict
from .data0_xinsider_com_system_api import Data0XinsiderComSystemApi, Data0XinsiderComSystemApiDict
from .data0_xinsider_com_traders_api import Data0XinsiderComTradersApi, Data0XinsiderComTradersApiDict
from .data0_xinsider_com_usage_api import Data0XinsiderComUsageApi, Data0XinsiderComUsageApiDict
from .data_quality import DataQuality, DataQualityDict
from .data_quality0_xinsider_com_traders_api import (
    DataQuality0XinsiderComTradersApi,
    DataQuality0XinsiderComTradersApiDict,
)
from .data_quality_api_v1_positions_response import (
    DataQualityApiV1PositionsResponse,
    DataQualityApiV1PositionsResponseDict,
)
from .data_quality_group import DataQualityGroup, DataQualityGroupDict
from .data_quality_trader import DataQualityTrader, DataQualityTraderDict
from .data_quality_variant_zujkps import DataQualityVariantZujkps, DataQualityVariantZujkpsDict
from .data_whale_dataset_job import DataWhaleDatasetJob, DataWhaleDatasetJobDict
from .drawdown import Drawdown, DrawdownDict
from .edge_hunter_board import EdgeHunterBoard, EdgeHunterBoardDict
from .edge_hunter_board_response import EdgeHunterBoardResponse, EdgeHunterBoardResponseDict
from .edge_hunter_category_skill import EdgeHunterCategorySkill, EdgeHunterCategorySkillDict
from .edge_hunter_category_skill_edge_hunter_signal import (
    EdgeHunterCategorySkillEdgeHunterSignal,
    EdgeHunterCategorySkillEdgeHunterSignalDict,
)
from .edge_hunter_funnel_report import EdgeHunterFunnelReport, EdgeHunterFunnelReportDict
from .edge_hunter_market_context import EdgeHunterMarketContext, EdgeHunterMarketContextDict
from .edge_hunter_observation import EdgeHunterObservation, EdgeHunterObservationDict
from .edge_hunter_observation_coverage import EdgeHunterObservationCoverage, EdgeHunterObservationCoverageDict
from .edge_hunter_observation_degradation_reason import (
    EdgeHunterObservationDegradationReason,
    EdgeHunterObservationDegradationReasonDict,
)
from .edge_hunter_observation_departure import EdgeHunterObservationDeparture, EdgeHunterObservationDepartureDict
from .edge_hunter_observations_response import EdgeHunterObservationsResponse, EdgeHunterObservationsResponseDict
from .edge_hunter_outcome import EdgeHunterOutcome, EdgeHunterOutcomeDict
from .edge_hunter_participant import EdgeHunterParticipant, EdgeHunterParticipantDict
from .edge_hunter_price import EdgeHunterPrice, EdgeHunterPriceDict
from .edge_hunter_ranked_signal import EdgeHunterRankedSignal, EdgeHunterRankedSignalDict
from .edge_hunter_row import EdgeHunterRow, EdgeHunterRowDict
from .edge_hunter_selection import EdgeHunterSelection, EdgeHunterSelectionDict
from .edge_hunter_selection_variant_kmgtju import EdgeHunterSelectionVariantKmgtju, EdgeHunterSelectionVariantKmgtjuDict
from .edge_hunter_signal import EdgeHunterSignal, EdgeHunterSignalDict
from .edge_hunter_signals_response import EdgeHunterSignalsResponse, EdgeHunterSignalsResponseDict
from .edge_hunter_sport_funnel_report import EdgeHunterSportFunnelReport, EdgeHunterSportFunnelReportDict
from .entitlement import Entitlement, EntitlementDict
from .entry import Entry, EntryDict
from .error import Error, ErrorDict
from .error0_xinsider_com_games_api import Error0XinsiderComGamesApi, Error0XinsiderComGamesApiDict
from .error0_xinsider_com_markets_api import Error0XinsiderComMarketsApi, Error0XinsiderComMarketsApiDict
from .error0_xinsider_com_mcp_api import Error0XinsiderComMcpApi, Error0XinsiderComMcpApiDict
from .error_with_doc_url import ErrorWithDocUrl, ErrorWithDocUrlDict
from .event_replay_event import EventReplayEvent, EventReplayEventDict
from .event_replay_freshness import EventReplayFreshness, EventReplayFreshnessDict
from .event_replay_meta import EventReplayMeta, EventReplayMetaDict
from .event_replay_source import EventReplaySource, EventReplaySourceDict
from .exact_decimal import ExactDecimal, ExactDecimalDict
from .exact_decimal_position_exact import ExactDecimalPositionExact, ExactDecimalPositionExactDict
from .exact_decimal_trader_pnl_exact import ExactDecimalTraderPnlExact, ExactDecimalTraderPnlExactDict
from .exact_decimal_trader_stats_exact import ExactDecimalTraderStatsExact, ExactDecimalTraderStatsExactDict
from .explore_facet_value import ExploreFacetValue, ExploreFacetValueDict
from .explore_facets import ExploreFacets, ExploreFacetsDict
from .explore_group import ExploreGroup, ExploreGroupDict
from .explore_market import ExploreMarket, ExploreMarketDict
from .explore_standalone import ExploreStandalone, ExploreStandaloneDict
from .export_completeness import ExportCompleteness, ExportCompletenessDict
from .export_counts import ExportCounts, ExportCountsDict
from .export_job_cancelled_data import ExportJobCancelledData, ExportJobCancelledDataDict
from .export_job_cancelled_request import ExportJobCancelledRequest, ExportJobCancelledRequestDict
from .export_job_expired_data import ExportJobExpiredData, ExportJobExpiredDataDict
from .export_job_expired_request import ExportJobExpiredRequest, ExportJobExpiredRequestDict
from .export_job_failed_data import ExportJobFailedData, ExportJobFailedDataDict
from .export_job_failed_request import ExportJobFailedRequest, ExportJobFailedRequestDict
from .export_job_ready_data import ExportJobReadyData, ExportJobReadyDataDict
from .export_job_ready_request import ExportJobReadyRequest, ExportJobReadyRequestDict
from .export_source_range import ExportSourceRange, ExportSourceRangeDict
from .export_volume_reconciliation import ExportVolumeReconciliation, ExportVolumeReconciliationDict
from .filters import Filters, FiltersDict
from .freshness import Freshness, FreshnessDict
from .freshness_failure import FreshnessFailure, FreshnessFailureDict
from .freshness_market_snapshot import FreshnessMarketSnapshot, FreshnessMarketSnapshotDict
from .game import Game, GameDict
from .game_competitor import GameCompetitor, GameCompetitorDict
from .game_coverage import GameCoverage, GameCoverageDict
from .game_freshness import GameFreshness, GameFreshnessDict
from .game_market import GameMarket, GameMarketDict
from .game_market_price_competitor import GameMarketPriceCompetitor, GameMarketPriceCompetitorDict
from .game_market_price_incomplete import GameMarketPriceIncomplete, GameMarketPriceIncompleteDict
from .game_market_price_invalid import GameMarketPriceInvalid, GameMarketPriceInvalidDict
from .game_market_price_paired import GameMarketPricePaired, GameMarketPricePairedDict
from .game_market_prices import GameMarketPrices, GameMarketPricesDict
from .game_market_prices_game_market import GameMarketPricesGameMarket, GameMarketPricesGameMarketDict
from .game_status import GameStatus, GameStatusDict
from .games_coverage import GamesCoverage, GamesCoverageDict
from .holder_category_evidence import HolderCategoryEvidence, HolderCategoryEvidenceDict
from .holding import Holding, HoldingDict
from .insider_radar_flag_raised_request import InsiderRadarFlagRaisedRequest, InsiderRadarFlagRaisedRequestDict
from .large_export_policy import LargeExportPolicy, LargeExportPolicyDict
from .large_position import LargePosition, LargePositionDict
from .large_positions_updated_data import LargePositionsUpdatedData, LargePositionsUpdatedDataDict
from .large_positions_updated_request import LargePositionsUpdatedRequest, LargePositionsUpdatedRequestDict
from .large_trade import LargeTrade, LargeTradeDict
from .large_trade_detail import LargeTradeDetail, LargeTradeDetailDict
from .large_trade_history_meta import LargeTradeHistoryMeta, LargeTradeHistoryMetaDict
from .large_trade_inserted_v2_data import LargeTradeInsertedV2Data, LargeTradeInsertedV2DataDict
from .large_trade_inserted_v2_request import LargeTradeInsertedV2Request, LargeTradeInsertedV2RequestDict
from .large_trade_subscription_filters import LargeTradeSubscriptionFilters, LargeTradeSubscriptionFiltersDict
from .large_trades_inserted_data import LargeTradesInsertedData, LargeTradesInsertedDataDict
from .large_trades_inserted_request import LargeTradesInsertedRequest, LargeTradesInsertedRequestDict
from .leaderboard_entry import LeaderboardEntry, LeaderboardEntryDict
from .liquidity import Liquidity, LiquidityDict
from .live_access import LiveAccess, LiveAccessDict
from .live_score import LiveScore, LiveScoreDict
from .live_sports_score_entry import LiveSportsScoreEntry, LiveSportsScoreEntryDict
from .live_sports_updated_data import LiveSportsUpdatedData, LiveSportsUpdatedDataDict
from .live_sports_updated_request import LiveSportsUpdatedRequest, LiveSportsUpdatedRequestDict
from .locked_pick import LockedPick, LockedPickDict
from .market import Market, MarketDict
from .market0_xinsider_com_insider_radar_api import (
    Market0XinsiderComInsiderRadarApi,
    Market0XinsiderComInsiderRadarApiDict,
)
from .market0_xinsider_com_large_positions_api import (
    Market0XinsiderComLargePositionsApi,
    Market0XinsiderComLargePositionsApiDict,
)
from .market0_xinsider_com_markets_api import Market0XinsiderComMarketsApi, Market0XinsiderComMarketsApiDict
from .market0_xinsider_com_positions_api import Market0XinsiderComPositionsApi, Market0XinsiderComPositionsApiDict
from .market_candles import MarketCandles, MarketCandlesDict
from .market_flow import MarketFlow, MarketFlowDict
from .market_holder import MarketHolder, MarketHolderDict
from .market_holders_market import MarketHoldersMarket, MarketHoldersMarketDict
from .market_holders_scan import MarketHoldersScan, MarketHoldersScanDict
from .market_holders_side_grades import MarketHoldersSideGrades, MarketHoldersSideGradesDict
from .market_holders_totals import MarketHoldersTotals, MarketHoldersTotalsDict
from .market_market_snapshot import MarketMarketSnapshot, MarketMarketSnapshotDict
from .market_search_result import MarketSearchResult, MarketSearchResultDict
from .market_smart_money_flow_market import MarketSmartMoneyFlowMarket, MarketSmartMoneyFlowMarketDict
from .market_snapshot import MarketSnapshot, MarketSnapshotDict
from .market_snapshot_freshness import MarketSnapshotFreshness, MarketSnapshotFreshnessDict
from .market_snapshot_freshness_freshness import MarketSnapshotFreshnessFreshness, MarketSnapshotFreshnessFreshnessDict
from .market_snapshot_top_of_book import MarketSnapshotTopOfBook, MarketSnapshotTopOfBookDict
from .market_snapshot_trust import MarketSnapshotTrust, MarketSnapshotTrustDict
from .market_snapshot_trust_market_snapshot import (
    MarketSnapshotTrustMarketSnapshot,
    MarketSnapshotTrustMarketSnapshotDict,
)
from .mcp_json_rpc_error import McpJsonRpcError, McpJsonRpcErrorDict
from .mcp_json_rpc_error_error import McpJsonRpcErrorError, McpJsonRpcErrorErrorDict
from .monthly import Monthly, MonthlyDict
from .monthly_quota import MonthlyQuota, MonthlyQuotaDict
from .observation import Observation, ObservationDict
from .outcome_candles import OutcomeCandles, OutcomeCandlesDict
from .outcome_market_snapshot import OutcomeMarketSnapshot, OutcomeMarketSnapshotDict
from .payload import Payload, PayloadDict
from .pick_holder import PickHolder, PickHolderDict
from .pick_lead_backer import PickLeadBacker, PickLeadBackerDict
from .pick_lead_backer_pick_of_the_day import PickLeadBackerPickOfTheDay, PickLeadBackerPickOfTheDayDict
from .pick_of_the_day import PickOfTheDay, PickOfTheDayDict
from .pick_of_the_day_archive import PickOfTheDayArchive, PickOfTheDayArchiveDict
from .pick_of_the_day_archive_day import PickOfTheDayArchiveDay, PickOfTheDayArchiveDayDict
from .pick_of_the_day_archive_entry import PickOfTheDayArchiveEntry, PickOfTheDayArchiveEntryDict
from .pick_of_the_day_commitment_payload_v1 import PickOfTheDayCommitmentPayloadV1, PickOfTheDayCommitmentPayloadV1Dict
from .pick_of_the_day_commitment_payload_v2 import PickOfTheDayCommitmentPayloadV2, PickOfTheDayCommitmentPayloadV2Dict
from .pick_of_the_day_hit_rate import PickOfTheDayHitRate, PickOfTheDayHitRateDict
from .pick_of_the_day_ledger import PickOfTheDayLedger, PickOfTheDayLedgerDict
from .pick_of_the_day_ledger_opened_entry import PickOfTheDayLedgerOpenedEntry, PickOfTheDayLedgerOpenedEntryDict
from .pick_of_the_day_ledger_sealed_entry import PickOfTheDayLedgerSealedEntry, PickOfTheDayLedgerSealedEntryDict
from .pick_of_the_day_ledger_uncommitted_entry import (
    PickOfTheDayLedgerUncommittedEntry,
    PickOfTheDayLedgerUncommittedEntryDict,
)
from .pick_of_the_day_no_entitled_picks import PickOfTheDayNoEntitledPicks, PickOfTheDayNoEntitledPicksDict
from .pick_of_the_day_uncommitted_payload import PickOfTheDayUncommittedPayload, PickOfTheDayUncommittedPayloadDict
from .pick_sports_context import PickSportsContext, PickSportsContextDict
from .pick_sports_team import PickSportsTeam, PickSportsTeamDict
from .platform_capabilities import PlatformCapabilities, PlatformCapabilitiesDict
from .platforms import Platforms, PlatformsDict
from .platforms_with_polymarket import PlatformsWithPolymarket, PlatformsWithPolymarketDict
from .pnl import Pnl, PnlDict
from .pnl_correction import PnlCorrection, PnlCorrectionDict
from .pnl_correction_leaderboard_entry import PnlCorrectionLeaderboardEntry, PnlCorrectionLeaderboardEntryDict
from .pnl_correction_pnl import PnlCorrectionPnl, PnlCorrectionPnlDict
from .pnl_correction_trending_wallet import PnlCorrectionTrendingWallet, PnlCorrectionTrendingWalletDict
from .position import Position, PositionDict
from .position_exact import PositionExact, PositionExactDict
from .position_exact_position import PositionExactPosition, PositionExactPositionDict
from .position_summary import PositionSummary, PositionSummaryDict
from .position_timeline_event import PositionTimelineEvent, PositionTimelineEventDict
from .potd_entry_authorization import PotdEntryAuthorization, PotdEntryAuthorizationDict
from .potd_entry_authorization_pick_of_the_day import (
    PotdEntryAuthorizationPickOfTheDay,
    PotdEntryAuthorizationPickOfTheDayDict,
)
from .proof_pending_pick_slot import ProofPendingPickSlot, ProofPendingPickSlotDict
from .qualifying_expert import QualifyingExpert, QualifyingExpertDict
from .quant_metrics import QuantMetrics, QuantMetricsDict
from .rate_limit import RateLimit, RateLimitDict
from .realized import Realized, RealizedDict
from .replay import Replay, ReplayDict
from .report_payload import ReportPayload, ReportPayloadDict
from .report_reconciliation import ReportReconciliation, ReportReconciliationDict
from .report_snapshot import ReportSnapshot, ReportSnapshotDict
from .report_source_range import ReportSourceRange, ReportSourceRangeDict
from .response_meta import ResponseMeta, ResponseMetaDict
from .retention import Retention, RetentionDict
from .sandbox import Sandbox, SandboxDict
from .scheduled_pick_slot import ScheduledPickSlot, ScheduledPickSlotDict
from .score_cell import ScoreCell, ScoreCellDict
from .score_components import ScoreComponents, ScoreComponentsDict
from .scores0_xinsider_com_insider_radar_api import (
    Scores0XinsiderComInsiderRadarApi,
    Scores0XinsiderComInsiderRadarApiDict,
)
from .series import Series, SeriesDict
from .sharp_money import SharpMoney, SharpMoneyDict
from .sharp_money_flow_detected_data import SharpMoneyFlowDetectedData, SharpMoneyFlowDetectedDataDict
from .sharp_money_flow_detected_request import SharpMoneyFlowDetectedRequest, SharpMoneyFlowDetectedRequestDict
from .sharp_money_smart_money_flow_market import SharpMoneySmartMoneyFlowMarket, SharpMoneySmartMoneyFlowMarketDict
from .smart_money import SmartMoney, SmartMoneyDict
from .smart_money_flow_detected_request import SmartMoneyFlowDetectedRequest, SmartMoneyFlowDetectedRequestDict
from .smart_money_flow_market import SmartMoneyFlowMarket, SmartMoneyFlowMarketDict
from .smart_money_smart_money_flow_market import SmartMoneySmartMoneyFlowMarket, SmartMoneySmartMoneyFlowMarketDict
from .snapshot import Snapshot, SnapshotDict
from .snapshot_completeness import SnapshotCompleteness, SnapshotCompletenessDict
from .snapshot_state import SnapshotState, SnapshotStateDict
from .source0_xinsider_com_large_trades_api import (
    Source0XinsiderComLargeTradesApi,
    Source0XinsiderComLargeTradesApiDict,
)
from .sports import Sports, SportsDict
from .stats import Stats, StatsDict
from .stats_trader_pnl import StatsTraderPnl, StatsTraderPnlDict
from .strategy0_xinsider_com_traders_api import Strategy0XinsiderComTradersApi, Strategy0XinsiderComTradersApiDict
from .subsystems import Subsystems, SubsystemsDict
from .suspicious_trade import SuspiciousTrade, SuspiciousTradeDict
from .suspicious_trade_flagged_data import SuspiciousTradeFlaggedData, SuspiciousTradeFlaggedDataDict
from .suspicious_trade_flagged_request import SuspiciousTradeFlaggedRequest, SuspiciousTradeFlaggedRequestDict
from .tennis_points import TennisPoints, TennisPointsDict
from .tennis_ranking import TennisRanking, TennisRankingDict
from .top_large_trade import TopLargeTrade, TopLargeTradeDict
from .top_position import TopPosition, TopPositionDict
from .top_whale_trade import TopWhaleTrade, TopWhaleTradeDict
from .trader import Trader, TraderDict
from .trader0_xinsider_com_insider_radar_api import (
    Trader0XinsiderComInsiderRadarApi,
    Trader0XinsiderComInsiderRadarApiDict,
)
from .trader0_xinsider_com_large_positions_api import (
    Trader0XinsiderComLargePositionsApi,
    Trader0XinsiderComLargePositionsApiDict,
)
from .trader0_xinsider_com_positions_api import Trader0XinsiderComPositionsApi, Trader0XinsiderComPositionsApiDict
from .trader0_xinsider_com_traders_api import Trader0XinsiderComTradersApi, Trader0XinsiderComTradersApiDict
from .trader_category_record import TraderCategoryRecord, TraderCategoryRecordDict
from .trader_category_records import TraderCategoryRecords, TraderCategoryRecordsDict
from .trader_context import TraderContext, TraderContextDict
from .trader_esports_game_record import TraderEsportsGameRecord, TraderEsportsGameRecordDict
from .trader_export_artifact_manifest import TraderExportArtifactManifest, TraderExportArtifactManifestDict
from .trader_export_category_watermark import TraderExportCategoryWatermark, TraderExportCategoryWatermarkDict
from .trader_export_generation import TraderExportGeneration, TraderExportGenerationDict
from .trader_export_job import TraderExportJob, TraderExportJobDict
from .trader_export_pnl_watermark import TraderExportPnlWatermark, TraderExportPnlWatermarkDict
from .trader_export_position_watermark import TraderExportPositionWatermark, TraderExportPositionWatermarkDict
from .trader_export_snapshot import TraderExportSnapshot, TraderExportSnapshotDict
from .trader_export_source_watermarks import TraderExportSourceWatermarks, TraderExportSourceWatermarksDict
from .trader_export_trade_watermark import TraderExportTradeWatermark, TraderExportTradeWatermarkDict
from .trader_grade_at import TraderGradeAt, TraderGradeAtDict
from .trader_pnl import TraderPnl, TraderPnlDict
from .trader_pnl_exact import TraderPnlExact, TraderPnlExactDict
from .trader_pnl_exact_pnl import TraderPnlExactPnl, TraderPnlExactPnlDict
from .trader_pnl_in_scope import TraderPnlInScope, TraderPnlInScopeDict
from .trader_pnl_in_scope_leaderboard_entry import (
    TraderPnlInScopeLeaderboardEntry,
    TraderPnlInScopeLeaderboardEntryDict,
)
from .trader_pnl_in_scope_pnl import TraderPnlInScopePnl, TraderPnlInScopePnlDict
from .trader_stats_exact import TraderStatsExact, TraderStatsExactDict
from .trader_stats_exact_stats import TraderStatsExactStats, TraderStatsExactStatsDict
from .trader_synced_data import TraderSyncedData, TraderSyncedDataDict
from .trader_synced_request import TraderSyncedRequest, TraderSyncedRequestDict
from .trader_trust import TraderTrust, TraderTrustDict
from .trader_trust_trader import TraderTrustTrader, TraderTrustTraderDict
from .trending_wallet import TrendingWallet, TrendingWalletDict
from .trust_completeness import TrustCompleteness, TrustCompletenessDict
from .trust_freshness import TrustFreshness, TrustFreshnessDict
from .trust_metadata import TrustMetadata, TrustMetadataDict
from .trust_metadata_trader_trust import TrustMetadataTraderTrust, TrustMetadataTraderTrustDict
from .trust_metadata_trader_trust_variant_fgmfgx import (
    TrustMetadataTraderTrustVariantFgmfgx,
    TrustMetadataTraderTrustVariantFgmfgxDict,
)
from .trust_metadata_trader_trust_variant_hlytew import (
    TrustMetadataTraderTrustVariantHlytew,
    TrustMetadataTraderTrustVariantHlytewDict,
)
from .trust_metadata_trader_trust_variant_nmifkl import (
    TrustMetadataTraderTrustVariantNmifkl,
    TrustMetadataTraderTrustVariantNmifklDict,
)
from .trust_metadata_trader_trust_variant_qvrawz import (
    TrustMetadataTraderTrustVariantQvrawz,
    TrustMetadataTraderTrustVariantQvrawzDict,
)
from .trust_metadata_trader_trust_variant_retkza import (
    TrustMetadataTraderTrustVariantRetkza,
    TrustMetadataTraderTrustVariantRetkzaDict,
)
from .trust_metadata_trader_trust_variant_ykhbuc import (
    TrustMetadataTraderTrustVariantYkhbuc,
    TrustMetadataTraderTrustVariantYkhbucDict,
)
from .trust_metadata_variant_oybern import TrustMetadataVariantOybern, TrustMetadataVariantOybernDict
from .trust_reconciliation import TrustReconciliation, TrustReconciliationDict
from .trust_source import TrustSource, TrustSourceDict
from .unions import (
    ApiV1EdgeHunterResponse,
    ApiV1EdgeHunterResponseDict,
    Data0XinsiderComMcpApi,
    Data0XinsiderComMcpApiDict,
    Data0XinsiderComPickOfTheDayApi,
    Data0XinsiderComPickOfTheDayApiDict,
    ExploreEntry,
    ExploreEntryDict,
    GameMarketProviderPrices,
    GameMarketProviderPricesDict,
    Id,
    IdApiV1McpRequest,
    IdApiV1McpRequestDict,
    IdDict,
    MinSize,
    MinSizeDict,
    PickOfTheDayCommitmentPayload,
    PickOfTheDayCommitmentPayloadDict,
    PickOfTheDayLedgerEntry,
    PickOfTheDayLedgerEntryDict,
)
from .update_webhook_request import UpdateWebhookRequest, UpdateWebhookRequestDict
from .usage import Usage, UsageDict
from .v1_async import V1Async, V1AsyncDict
from .verify_webhook_request import VerifyWebhookRequest, VerifyWebhookRequestDict
from .view0_xinsider_com_traders_api import View0XinsiderComTradersApi, View0XinsiderComTradersApiDict
from .wallet_grade_changed_data import WalletGradeChangedData, WalletGradeChangedDataDict
from .wallet_grade_changed_request import WalletGradeChangedRequest, WalletGradeChangedRequestDict
from .webhook_delivery import WebhookDelivery, WebhookDeliveryDict
from .webhook_endpoint import WebhookEndpoint, WebhookEndpointDict
from .webhook_event_descriptor import WebhookEventDescriptor, WebhookEventDescriptorDict
from .webhook_retry_policy import WebhookRetryPolicy, WebhookRetryPolicyDict
from .webhook_secret_rotation import WebhookSecretRotation, WebhookSecretRotationDict
from .webhook_verification import WebhookVerification, WebhookVerificationDict
from .webhook_verification_attempt import WebhookVerificationAttempt, WebhookVerificationAttemptDict
from .whale_dataset_artifact_manifest import WhaleDatasetArtifactManifest, WhaleDatasetArtifactManifestDict
from .whale_dataset_continuation import WhaleDatasetContinuation, WhaleDatasetContinuationDict
from .whale_dataset_filters import WhaleDatasetFilters, WhaleDatasetFiltersDict
from .whale_dataset_generation import WhaleDatasetGeneration, WhaleDatasetGenerationDict
from .whale_dataset_job import WhaleDatasetJob, WhaleDatasetJobDict
from .whale_trader_synced_request import WhaleTraderSyncedRequest, WhaleTraderSyncedRequestDict
from .whale_trades_inserted_request import WhaleTradesInsertedRequest, WhaleTradesInsertedRequestDict
from .year_total import YearTotal, YearTotalDict

__all__ = [
    "enums",
    "unions",
    "AccountIdentity",
    "AccountIdentityDict",
    "AgentRegistration",
    "AgentRegistrationDict",
    "All",
    "AllDict",
    "Anchor",
    "AnchorDict",
    "ApiDiscovery",
    "ApiDiscoveryDict",
    "ApiError0XinsiderComMcpApi",
    "ApiError0XinsiderComMcpApiDict",
    "ApiErrorBody",
    "ApiErrorBody0XinsiderComTradersApi",
    "ApiErrorBody0XinsiderComTradersApiDict",
    "ApiErrorBodyDict",
    "ApiErrorError",
    "ApiErrorError0XinsiderComMcpApi",
    "ApiErrorError0XinsiderComMcpApiDict",
    "ApiErrorErrorDict",
    "ApiErrorModel",
    "ApiErrorModelDict",
    "ApiV1AgentsRegisterResponse",
    "ApiV1AgentsRegisterResponseDict",
    "ApiV1ContentSearchResponse",
    "ApiV1ContentSearchResponseDict",
    "ApiV1CoverageResponse",
    "ApiV1CoverageResponseDict",
    "ApiV1DatasetsWhaleTradesRequest",
    "ApiV1DatasetsWhaleTradesRequestDict",
    "ApiV1EdgeHunterResponse",
    "ApiV1EdgeHunterResponseDict",
    "ApiV1EventsFeedSinceResponse",
    "ApiV1EventsFeedSinceResponseDict",
    "ApiV1GamesResponse",
    "ApiV1GamesResponseDict",
    "ApiV1GamesResponseGetGame",
    "ApiV1GamesResponseGetGameDict",
    "ApiV1HealthResponse",
    "ApiV1HealthResponseDict",
    "ApiV1InsiderRadarResponse",
    "ApiV1InsiderRadarResponseDict",
    "ApiV1InsiderRadarResponseGetInsiderRadarFlag",
    "ApiV1InsiderRadarResponseGetInsiderRadarFlagDict",
    "ApiV1LargePositionsResponse",
    "ApiV1LargePositionsResponseDict",
    "ApiV1LargeTradesCounterpartiesExecutionsMakersResponse",
    "ApiV1LargeTradesCounterpartiesExecutionsMakersResponseDict",
    "ApiV1LargeTradesCounterpartiesExecutionsResponse",
    "ApiV1LargeTradesCounterpartiesExecutionsResponseDict",
    "ApiV1LargeTradesHistoryResponse",
    "ApiV1LargeTradesHistoryResponseDict",
    "ApiV1LargeTradesResponse",
    "ApiV1LargeTradesResponseDict",
    "ApiV1LargeTradesResponseGetLargeTrade",
    "ApiV1LargeTradesResponseGetLargeTradeDict",
    "ApiV1LeaderboardResponse",
    "ApiV1LeaderboardResponseDict",
    "ApiV1LeaderboardTrendingResponse",
    "ApiV1LeaderboardTrendingResponseDict",
    "ApiV1MarketCandlesResponse",
    "ApiV1MarketCandlesResponseDict",
    "ApiV1MarketFlowResponse",
    "ApiV1MarketFlowResponseDict",
    "ApiV1MarketHoldersResponse",
    "ApiV1MarketHoldersResponseDict",
    "ApiV1MarketIntelResponse",
    "ApiV1MarketIntelResponseDict",
    "ApiV1MarketSnapshotResponse",
    "ApiV1MarketSnapshotResponseDict",
    "ApiV1MarketsExploreResponse",
    "ApiV1MarketsExploreResponseDict",
    "ApiV1MarketsFlowBatchRequest",
    "ApiV1MarketsFlowBatchRequestDict",
    "ApiV1MarketsFlowBatchResponse",
    "ApiV1MarketsFlowBatchResponseDict",
    "ApiV1MarketsIntelBatchRequest",
    "ApiV1MarketsIntelBatchRequestDict",
    "ApiV1MarketsIntelBatchResponse",
    "ApiV1MarketsIntelBatchResponseDict",
    "ApiV1MarketsSearchResponse",
    "ApiV1MarketsSearchResponseDict",
    "ApiV1MarketsSharpMoneyFlowsResponse",
    "ApiV1MarketsSharpMoneyFlowsResponseDict",
    "ApiV1MarketsSmartMoneyFlowsResponse",
    "ApiV1MarketsSmartMoneyFlowsResponseDict",
    "ApiV1McpRequest",
    "ApiV1McpRequestDict",
    "ApiV1McpResponse",
    "ApiV1McpResponseDict",
    "ApiV1PickOfTheDayArchiveResponse",
    "ApiV1PickOfTheDayArchiveResponseDict",
    "ApiV1PickOfTheDayLedgerResponse",
    "ApiV1PickOfTheDayLedgerResponseDict",
    "ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntry",
    "ApiV1PickOfTheDayLedgerResponseGetPickOfTheDayLedgerEntryDict",
    "ApiV1PickOfTheDayResponse",
    "ApiV1PickOfTheDayResponseDict",
    "ApiV1PlatformsResponse",
    "ApiV1PlatformsResponseDict",
    "ApiV1PositionsResponse",
    "ApiV1PositionsResponseDict",
    "ApiV1ReportsDailyResponse",
    "ApiV1ReportsDailyResponseDict",
    "ApiV1ReportsMonthlyResponse",
    "ApiV1ReportsMonthlyResponseDict",
    "ApiV1ReportsResponse",
    "ApiV1ReportsResponseDict",
    "ApiV1ReportsWeeklyResponse",
    "ApiV1ReportsWeeklyResponseDict",
    "ApiV1Response",
    "ApiV1ResponseDict",
    "ApiV1SuspiciousTradesResponse",
    "ApiV1SuspiciousTradesResponseDict",
    "ApiV1SuspiciousTradesResponseGetSuspiciousTrade",
    "ApiV1SuspiciousTradesResponseGetSuspiciousTradeDict",
    "ApiV1TraderCategoriesResponse",
    "ApiV1TraderCategoriesResponseDict",
    "ApiV1TraderContextResponse",
    "ApiV1TraderContextResponseDict",
    "ApiV1TraderExportResponse",
    "ApiV1TraderExportResponseDict",
    "ApiV1TraderGradeAtResponse",
    "ApiV1TraderGradeAtResponseDict",
    "ApiV1TraderPnlResponse",
    "ApiV1TraderPnlResponseDict",
    "ApiV1TraderPositionTimelineResponse",
    "ApiV1TraderPositionTimelineResponseDict",
    "ApiV1TraderResponse",
    "ApiV1TraderResponseDict",
    "ApiV1TradersBatchRequest",
    "ApiV1TradersBatchRequestDict",
    "ApiV1TradersBatchResponse",
    "ApiV1TradersBatchResponseDict",
    "ApiV1TradersPositionTimelineResponse",
    "ApiV1TradersPositionTimelineResponseDict",
    "ApiV1WebhooksDeliveriesRedeliverResponse",
    "ApiV1WebhooksDeliveriesRedeliverResponseDict",
    "ApiV1WebhooksDeliveriesResponse",
    "ApiV1WebhooksDeliveriesResponseDict",
    "ApiV1WebhooksEventsResponse",
    "ApiV1WebhooksEventsResponseDict",
    "ApiV1WebhooksResponse",
    "ApiV1WebhooksResponseDict",
    "ApiV1WebhooksResponseWithoutHasMore",
    "ApiV1WebhooksResponseWithoutHasMoreDict",
    "ApiV1WebhooksRotateSecretActivateResponse",
    "ApiV1WebhooksRotateSecretActivateResponseDict",
    "ApiV1WebhooksRotateSecretPrepareResponse",
    "ApiV1WebhooksRotateSecretPrepareResponseDict",
    "ApiV1WebhooksRotateSecretResponse",
    "ApiV1WebhooksRotateSecretResponseDict",
    "ApiV1WebhooksRotateSecretRetireResponse",
    "ApiV1WebhooksRotateSecretRetireResponseDict",
    "ApiV1WebhooksVerificationAttemptsResponse",
    "ApiV1WebhooksVerificationAttemptsResponseDict",
    "ApiV1WebhooksVerifyResponse",
    "ApiV1WebhooksVerifyResponseDict",
    "ApiV1WhaleTradesCounterpartiesExecutionsMakersResponse",
    "ApiV1WhaleTradesCounterpartiesExecutionsMakersResponseDict",
    "ApiV1WhaleTradesCounterpartiesExecutionsResponse",
    "ApiV1WhaleTradesCounterpartiesExecutionsResponseDict",
    "ApiV1WhaleTradesHistoryResponse",
    "ApiV1WhaleTradesHistoryResponseDict",
    "ApiV1WhaleTradesResponse",
    "ApiV1WhaleTradesResponseDict",
    "ApiV1WhaleTradesResponseGetWhaleTrade",
    "ApiV1WhaleTradesResponseGetWhaleTradeDict",
    "Artifact",
    "ArtifactData",
    "ArtifactDataDict",
    "ArtifactDict",
    "BackgroundJobs",
    "BackgroundJobsDict",
    "BatchMarketFlowItem",
    "BatchMarketFlowItemDict",
    "BatchRateLimitMeta",
    "BatchRateLimitMetaDict",
    "BatchResponseMeta",
    "BatchResponseMetaDict",
    "BatchTraderItem",
    "BatchTraderItemDict",
    "Candle",
    "CandleDict",
    "CategorySkillModelReadiness",
    "CategorySkillModelReadinessDict",
    "CategorySkillStatusCounts",
    "CategorySkillStatusCountsDict",
    "CategorySkillV2",
    "CategorySkillV2Dict",
    "CategoryWinRecord",
    "CategoryWinRecord0XinsiderComPickOfTheDayApi",
    "CategoryWinRecord0XinsiderComPickOfTheDayApiDict",
    "CategoryWinRecordDict",
    "Combo",
    "ComboCoverage",
    "ComboCoverageCursor",
    "ComboCoverageCursorDict",
    "ComboCoverageDict",
    "ComboDetail",
    "ComboDetailDict",
    "ComboDict",
    "ComboFill",
    "ComboFillDict",
    "ComboFillsResponse",
    "ComboFillsResponseDict",
    "ComboLeg",
    "ComboLegDict",
    "ComboLegMarket",
    "ComboLegMarketDict",
    "ComboLifecycleStats",
    "ComboLifecycleStatsDict",
    "ComboLiveCount",
    "ComboLiveCountDict",
    "ComboResponse",
    "ComboResponseDict",
    "ComboTotals",
    "ComboTotalsDict",
    "ComboWindowStats",
    "ComboWindowStatsDict",
    "CombosSummary",
    "CombosSummaryDict",
    "CombosSummaryResponse",
    "CombosSummaryResponseDict",
    "Completeness",
    "Completeness0XinsiderComLargeTradesApi",
    "Completeness0XinsiderComLargeTradesApiDict",
    "CompletenessDict",
    "ContentSearchResult",
    "ContentSearchResultDict",
    "CounterpartyAnalysis",
    "CounterpartyAnalysisDict",
    "CounterpartyExecution",
    "CounterpartyExecutionDict",
    "CounterpartyMakerPage",
    "CounterpartyMakerPageDict",
    "CounterpartyMatchBreakdown",
    "CounterpartyMatchBreakdownDict",
    "CounterpartyParticipant",
    "CounterpartyParticipantDict",
    "CreateWebhookRequest",
    "CreateWebhookRequestDict",
    "CreateWebhookVerificationAttemptRequest",
    "CreateWebhookVerificationAttemptRequestDict",
    "D7",
    "D7Dict",
    "DailyPnlSeries",
    "DailyPnlSeriesDict",
    "DailyUsage",
    "DailyUsageDict",
    "Data",
    "Data0XinsiderComMcpApi",
    "Data0XinsiderComMcpApiDict",
    "Data0XinsiderComPickOfTheDayApi",
    "Data0XinsiderComPickOfTheDayApiDict",
    "Data0XinsiderComSystemApi",
    "Data0XinsiderComSystemApiDict",
    "Data0XinsiderComTradersApi",
    "Data0XinsiderComTradersApiDict",
    "Data0XinsiderComUsageApi",
    "Data0XinsiderComUsageApiDict",
    "DataDict",
    "DataQuality",
    "DataQuality0XinsiderComTradersApi",
    "DataQuality0XinsiderComTradersApiDict",
    "DataQualityApiV1PositionsResponse",
    "DataQualityApiV1PositionsResponseDict",
    "DataQualityDict",
    "DataQualityGroup",
    "DataQualityGroupDict",
    "DataQualityTrader",
    "DataQualityTraderDict",
    "DataQualityVariantZujkps",
    "DataQualityVariantZujkpsDict",
    "DataWhaleDatasetJob",
    "DataWhaleDatasetJobDict",
    "Drawdown",
    "DrawdownDict",
    "EdgeHunterBoard",
    "EdgeHunterBoardDict",
    "EdgeHunterBoardResponse",
    "EdgeHunterBoardResponseDict",
    "EdgeHunterCategorySkill",
    "EdgeHunterCategorySkillDict",
    "EdgeHunterCategorySkillEdgeHunterSignal",
    "EdgeHunterCategorySkillEdgeHunterSignalDict",
    "EdgeHunterFunnelReport",
    "EdgeHunterFunnelReportDict",
    "EdgeHunterMarketContext",
    "EdgeHunterMarketContextDict",
    "EdgeHunterObservation",
    "EdgeHunterObservationCoverage",
    "EdgeHunterObservationCoverageDict",
    "EdgeHunterObservationDegradationReason",
    "EdgeHunterObservationDegradationReasonDict",
    "EdgeHunterObservationDeparture",
    "EdgeHunterObservationDepartureDict",
    "EdgeHunterObservationDict",
    "EdgeHunterObservationsResponse",
    "EdgeHunterObservationsResponseDict",
    "EdgeHunterOutcome",
    "EdgeHunterOutcomeDict",
    "EdgeHunterParticipant",
    "EdgeHunterParticipantDict",
    "EdgeHunterPrice",
    "EdgeHunterPriceDict",
    "EdgeHunterRankedSignal",
    "EdgeHunterRankedSignalDict",
    "EdgeHunterRow",
    "EdgeHunterRowDict",
    "EdgeHunterSelection",
    "EdgeHunterSelectionDict",
    "EdgeHunterSelectionVariantKmgtju",
    "EdgeHunterSelectionVariantKmgtjuDict",
    "EdgeHunterSignal",
    "EdgeHunterSignalDict",
    "EdgeHunterSignalsResponse",
    "EdgeHunterSignalsResponseDict",
    "EdgeHunterSportFunnelReport",
    "EdgeHunterSportFunnelReportDict",
    "Entitlement",
    "EntitlementDict",
    "Entry",
    "EntryDict",
    "Error",
    "Error0XinsiderComGamesApi",
    "Error0XinsiderComGamesApiDict",
    "Error0XinsiderComMarketsApi",
    "Error0XinsiderComMarketsApiDict",
    "Error0XinsiderComMcpApi",
    "Error0XinsiderComMcpApiDict",
    "ErrorDict",
    "ErrorWithDocUrl",
    "ErrorWithDocUrlDict",
    "EventReplayEvent",
    "EventReplayEventDict",
    "EventReplayFreshness",
    "EventReplayFreshnessDict",
    "EventReplayMeta",
    "EventReplayMetaDict",
    "EventReplaySource",
    "EventReplaySourceDict",
    "ExactDecimal",
    "ExactDecimalDict",
    "ExactDecimalPositionExact",
    "ExactDecimalPositionExactDict",
    "ExactDecimalTraderPnlExact",
    "ExactDecimalTraderPnlExactDict",
    "ExactDecimalTraderStatsExact",
    "ExactDecimalTraderStatsExactDict",
    "ExploreEntry",
    "ExploreEntryDict",
    "ExploreFacetValue",
    "ExploreFacetValueDict",
    "ExploreFacets",
    "ExploreFacetsDict",
    "ExploreGroup",
    "ExploreGroupDict",
    "ExploreMarket",
    "ExploreMarketDict",
    "ExploreStandalone",
    "ExploreStandaloneDict",
    "ExportCompleteness",
    "ExportCompletenessDict",
    "ExportCounts",
    "ExportCountsDict",
    "ExportJobCancelledData",
    "ExportJobCancelledDataDict",
    "ExportJobCancelledRequest",
    "ExportJobCancelledRequestDict",
    "ExportJobExpiredData",
    "ExportJobExpiredDataDict",
    "ExportJobExpiredRequest",
    "ExportJobExpiredRequestDict",
    "ExportJobFailedData",
    "ExportJobFailedDataDict",
    "ExportJobFailedRequest",
    "ExportJobFailedRequestDict",
    "ExportJobReadyData",
    "ExportJobReadyDataDict",
    "ExportJobReadyRequest",
    "ExportJobReadyRequestDict",
    "ExportSourceRange",
    "ExportSourceRangeDict",
    "ExportVolumeReconciliation",
    "ExportVolumeReconciliationDict",
    "Filters",
    "FiltersDict",
    "Freshness",
    "FreshnessDict",
    "FreshnessFailure",
    "FreshnessFailureDict",
    "FreshnessMarketSnapshot",
    "FreshnessMarketSnapshotDict",
    "Game",
    "GameCompetitor",
    "GameCompetitorDict",
    "GameCoverage",
    "GameCoverageDict",
    "GameDict",
    "GameFreshness",
    "GameFreshnessDict",
    "GameMarket",
    "GameMarketDict",
    "GameMarketPriceCompetitor",
    "GameMarketPriceCompetitorDict",
    "GameMarketPriceIncomplete",
    "GameMarketPriceIncompleteDict",
    "GameMarketPriceInvalid",
    "GameMarketPriceInvalidDict",
    "GameMarketPricePaired",
    "GameMarketPricePairedDict",
    "GameMarketPrices",
    "GameMarketPricesDict",
    "GameMarketPricesGameMarket",
    "GameMarketPricesGameMarketDict",
    "GameMarketProviderPrices",
    "GameMarketProviderPricesDict",
    "GameStatus",
    "GameStatusDict",
    "GamesCoverage",
    "GamesCoverageDict",
    "HolderCategoryEvidence",
    "HolderCategoryEvidenceDict",
    "Holding",
    "HoldingDict",
    "Id",
    "IdApiV1McpRequest",
    "IdApiV1McpRequestDict",
    "IdDict",
    "InsiderRadarFlagRaisedRequest",
    "InsiderRadarFlagRaisedRequestDict",
    "LargeExportPolicy",
    "LargeExportPolicyDict",
    "LargePosition",
    "LargePositionDict",
    "LargePositionsUpdatedData",
    "LargePositionsUpdatedDataDict",
    "LargePositionsUpdatedRequest",
    "LargePositionsUpdatedRequestDict",
    "LargeTrade",
    "LargeTradeDetail",
    "LargeTradeDetailDict",
    "LargeTradeDict",
    "LargeTradeHistoryMeta",
    "LargeTradeHistoryMetaDict",
    "LargeTradeInsertedV2Data",
    "LargeTradeInsertedV2DataDict",
    "LargeTradeInsertedV2Request",
    "LargeTradeInsertedV2RequestDict",
    "LargeTradeSubscriptionFilters",
    "LargeTradeSubscriptionFiltersDict",
    "LargeTradesInsertedData",
    "LargeTradesInsertedDataDict",
    "LargeTradesInsertedRequest",
    "LargeTradesInsertedRequestDict",
    "LeaderboardEntry",
    "LeaderboardEntryDict",
    "Liquidity",
    "LiquidityDict",
    "LiveAccess",
    "LiveAccessDict",
    "LiveScore",
    "LiveScoreDict",
    "LiveSportsScoreEntry",
    "LiveSportsScoreEntryDict",
    "LiveSportsUpdatedData",
    "LiveSportsUpdatedDataDict",
    "LiveSportsUpdatedRequest",
    "LiveSportsUpdatedRequestDict",
    "LockedPick",
    "LockedPickDict",
    "Market",
    "Market0XinsiderComInsiderRadarApi",
    "Market0XinsiderComInsiderRadarApiDict",
    "Market0XinsiderComLargePositionsApi",
    "Market0XinsiderComLargePositionsApiDict",
    "Market0XinsiderComMarketsApi",
    "Market0XinsiderComMarketsApiDict",
    "Market0XinsiderComPositionsApi",
    "Market0XinsiderComPositionsApiDict",
    "MarketCandles",
    "MarketCandlesDict",
    "MarketDict",
    "MarketFlow",
    "MarketFlowDict",
    "MarketHolder",
    "MarketHolderDict",
    "MarketHoldersMarket",
    "MarketHoldersMarketDict",
    "MarketHoldersScan",
    "MarketHoldersScanDict",
    "MarketHoldersSideGrades",
    "MarketHoldersSideGradesDict",
    "MarketHoldersTotals",
    "MarketHoldersTotalsDict",
    "MarketMarketSnapshot",
    "MarketMarketSnapshotDict",
    "MarketSearchResult",
    "MarketSearchResultDict",
    "MarketSmartMoneyFlowMarket",
    "MarketSmartMoneyFlowMarketDict",
    "MarketSnapshot",
    "MarketSnapshotDict",
    "MarketSnapshotFreshness",
    "MarketSnapshotFreshnessDict",
    "MarketSnapshotFreshnessFreshness",
    "MarketSnapshotFreshnessFreshnessDict",
    "MarketSnapshotTopOfBook",
    "MarketSnapshotTopOfBookDict",
    "MarketSnapshotTrust",
    "MarketSnapshotTrustDict",
    "MarketSnapshotTrustMarketSnapshot",
    "MarketSnapshotTrustMarketSnapshotDict",
    "McpJsonRpcError",
    "McpJsonRpcErrorDict",
    "McpJsonRpcErrorError",
    "McpJsonRpcErrorErrorDict",
    "MinSize",
    "MinSizeDict",
    "Monthly",
    "MonthlyDict",
    "MonthlyQuota",
    "MonthlyQuotaDict",
    "Observation",
    "ObservationDict",
    "OutcomeCandles",
    "OutcomeCandlesDict",
    "OutcomeMarketSnapshot",
    "OutcomeMarketSnapshotDict",
    "Payload",
    "PayloadDict",
    "PickHolder",
    "PickHolderDict",
    "PickLeadBacker",
    "PickLeadBackerDict",
    "PickLeadBackerPickOfTheDay",
    "PickLeadBackerPickOfTheDayDict",
    "PickOfTheDay",
    "PickOfTheDayArchive",
    "PickOfTheDayArchiveDay",
    "PickOfTheDayArchiveDayDict",
    "PickOfTheDayArchiveDict",
    "PickOfTheDayArchiveEntry",
    "PickOfTheDayArchiveEntryDict",
    "PickOfTheDayCommitmentPayload",
    "PickOfTheDayCommitmentPayloadDict",
    "PickOfTheDayCommitmentPayloadV1",
    "PickOfTheDayCommitmentPayloadV1Dict",
    "PickOfTheDayCommitmentPayloadV2",
    "PickOfTheDayCommitmentPayloadV2Dict",
    "PickOfTheDayDict",
    "PickOfTheDayHitRate",
    "PickOfTheDayHitRateDict",
    "PickOfTheDayLedger",
    "PickOfTheDayLedgerDict",
    "PickOfTheDayLedgerEntry",
    "PickOfTheDayLedgerEntryDict",
    "PickOfTheDayLedgerOpenedEntry",
    "PickOfTheDayLedgerOpenedEntryDict",
    "PickOfTheDayLedgerSealedEntry",
    "PickOfTheDayLedgerSealedEntryDict",
    "PickOfTheDayLedgerUncommittedEntry",
    "PickOfTheDayLedgerUncommittedEntryDict",
    "PickOfTheDayNoEntitledPicks",
    "PickOfTheDayNoEntitledPicksDict",
    "PickOfTheDayUncommittedPayload",
    "PickOfTheDayUncommittedPayloadDict",
    "PickSportsContext",
    "PickSportsContextDict",
    "PickSportsTeam",
    "PickSportsTeamDict",
    "PlatformCapabilities",
    "PlatformCapabilitiesDict",
    "Platforms",
    "PlatformsDict",
    "PlatformsWithPolymarket",
    "PlatformsWithPolymarketDict",
    "Pnl",
    "PnlCorrection",
    "PnlCorrectionDict",
    "PnlCorrectionLeaderboardEntry",
    "PnlCorrectionLeaderboardEntryDict",
    "PnlCorrectionPnl",
    "PnlCorrectionPnlDict",
    "PnlCorrectionTrendingWallet",
    "PnlCorrectionTrendingWalletDict",
    "PnlDict",
    "Position",
    "PositionDict",
    "PositionExact",
    "PositionExactDict",
    "PositionExactPosition",
    "PositionExactPositionDict",
    "PositionSummary",
    "PositionSummaryDict",
    "PositionTimelineEvent",
    "PositionTimelineEventDict",
    "PotdEntryAuthorization",
    "PotdEntryAuthorizationDict",
    "PotdEntryAuthorizationPickOfTheDay",
    "PotdEntryAuthorizationPickOfTheDayDict",
    "ProofPendingPickSlot",
    "ProofPendingPickSlotDict",
    "QualifyingExpert",
    "QualifyingExpertDict",
    "QuantMetrics",
    "QuantMetricsDict",
    "RateLimit",
    "RateLimitDict",
    "Realized",
    "RealizedDict",
    "Replay",
    "ReplayDict",
    "ReportPayload",
    "ReportPayloadDict",
    "ReportReconciliation",
    "ReportReconciliationDict",
    "ReportSnapshot",
    "ReportSnapshotDict",
    "ReportSourceRange",
    "ReportSourceRangeDict",
    "ResponseMeta",
    "ResponseMetaDict",
    "Retention",
    "RetentionDict",
    "Sandbox",
    "SandboxDict",
    "ScheduledPickSlot",
    "ScheduledPickSlotDict",
    "ScoreCell",
    "ScoreCellDict",
    "ScoreComponents",
    "ScoreComponentsDict",
    "Scores0XinsiderComInsiderRadarApi",
    "Scores0XinsiderComInsiderRadarApiDict",
    "Series",
    "SeriesDict",
    "SharpMoney",
    "SharpMoneyDict",
    "SharpMoneyFlowDetectedData",
    "SharpMoneyFlowDetectedDataDict",
    "SharpMoneyFlowDetectedRequest",
    "SharpMoneyFlowDetectedRequestDict",
    "SharpMoneySmartMoneyFlowMarket",
    "SharpMoneySmartMoneyFlowMarketDict",
    "SmartMoney",
    "SmartMoneyDict",
    "SmartMoneyFlowDetectedRequest",
    "SmartMoneyFlowDetectedRequestDict",
    "SmartMoneyFlowMarket",
    "SmartMoneyFlowMarketDict",
    "SmartMoneySmartMoneyFlowMarket",
    "SmartMoneySmartMoneyFlowMarketDict",
    "Snapshot",
    "SnapshotCompleteness",
    "SnapshotCompletenessDict",
    "SnapshotDict",
    "SnapshotState",
    "SnapshotStateDict",
    "Source0XinsiderComLargeTradesApi",
    "Source0XinsiderComLargeTradesApiDict",
    "Sports",
    "SportsDict",
    "Stats",
    "StatsDict",
    "StatsTraderPnl",
    "StatsTraderPnlDict",
    "Strategy0XinsiderComTradersApi",
    "Strategy0XinsiderComTradersApiDict",
    "Subsystems",
    "SubsystemsDict",
    "SuspiciousTrade",
    "SuspiciousTradeDict",
    "SuspiciousTradeFlaggedData",
    "SuspiciousTradeFlaggedDataDict",
    "SuspiciousTradeFlaggedRequest",
    "SuspiciousTradeFlaggedRequestDict",
    "TennisPoints",
    "TennisPointsDict",
    "TennisRanking",
    "TennisRankingDict",
    "TopLargeTrade",
    "TopLargeTradeDict",
    "TopPosition",
    "TopPositionDict",
    "TopWhaleTrade",
    "TopWhaleTradeDict",
    "Trader",
    "Trader0XinsiderComInsiderRadarApi",
    "Trader0XinsiderComInsiderRadarApiDict",
    "Trader0XinsiderComLargePositionsApi",
    "Trader0XinsiderComLargePositionsApiDict",
    "Trader0XinsiderComPositionsApi",
    "Trader0XinsiderComPositionsApiDict",
    "Trader0XinsiderComTradersApi",
    "Trader0XinsiderComTradersApiDict",
    "TraderCategoryRecord",
    "TraderCategoryRecordDict",
    "TraderCategoryRecords",
    "TraderCategoryRecordsDict",
    "TraderContext",
    "TraderContextDict",
    "TraderDict",
    "TraderEsportsGameRecord",
    "TraderEsportsGameRecordDict",
    "TraderExportArtifactManifest",
    "TraderExportArtifactManifestDict",
    "TraderExportCategoryWatermark",
    "TraderExportCategoryWatermarkDict",
    "TraderExportGeneration",
    "TraderExportGenerationDict",
    "TraderExportJob",
    "TraderExportJobDict",
    "TraderExportPnlWatermark",
    "TraderExportPnlWatermarkDict",
    "TraderExportPositionWatermark",
    "TraderExportPositionWatermarkDict",
    "TraderExportSnapshot",
    "TraderExportSnapshotDict",
    "TraderExportSourceWatermarks",
    "TraderExportSourceWatermarksDict",
    "TraderExportTradeWatermark",
    "TraderExportTradeWatermarkDict",
    "TraderGradeAt",
    "TraderGradeAtDict",
    "TraderPnl",
    "TraderPnlDict",
    "TraderPnlExact",
    "TraderPnlExactDict",
    "TraderPnlExactPnl",
    "TraderPnlExactPnlDict",
    "TraderPnlInScope",
    "TraderPnlInScopeDict",
    "TraderPnlInScopeLeaderboardEntry",
    "TraderPnlInScopeLeaderboardEntryDict",
    "TraderPnlInScopePnl",
    "TraderPnlInScopePnlDict",
    "TraderStatsExact",
    "TraderStatsExactDict",
    "TraderStatsExactStats",
    "TraderStatsExactStatsDict",
    "TraderSyncedData",
    "TraderSyncedDataDict",
    "TraderSyncedRequest",
    "TraderSyncedRequestDict",
    "TraderTrust",
    "TraderTrustDict",
    "TraderTrustTrader",
    "TraderTrustTraderDict",
    "TrendingWallet",
    "TrendingWalletDict",
    "TrustCompleteness",
    "TrustCompletenessDict",
    "TrustFreshness",
    "TrustFreshnessDict",
    "TrustMetadata",
    "TrustMetadataDict",
    "TrustMetadataTraderTrust",
    "TrustMetadataTraderTrustDict",
    "TrustMetadataTraderTrustVariantFgmfgx",
    "TrustMetadataTraderTrustVariantFgmfgxDict",
    "TrustMetadataTraderTrustVariantHlytew",
    "TrustMetadataTraderTrustVariantHlytewDict",
    "TrustMetadataTraderTrustVariantNmifkl",
    "TrustMetadataTraderTrustVariantNmifklDict",
    "TrustMetadataTraderTrustVariantQvrawz",
    "TrustMetadataTraderTrustVariantQvrawzDict",
    "TrustMetadataTraderTrustVariantRetkza",
    "TrustMetadataTraderTrustVariantRetkzaDict",
    "TrustMetadataTraderTrustVariantYkhbuc",
    "TrustMetadataTraderTrustVariantYkhbucDict",
    "TrustMetadataVariantOybern",
    "TrustMetadataVariantOybernDict",
    "TrustReconciliation",
    "TrustReconciliationDict",
    "TrustSource",
    "TrustSourceDict",
    "UpdateWebhookRequest",
    "UpdateWebhookRequestDict",
    "Usage",
    "UsageDict",
    "V1Async",
    "V1AsyncDict",
    "VerifyWebhookRequest",
    "VerifyWebhookRequestDict",
    "View0XinsiderComTradersApi",
    "View0XinsiderComTradersApiDict",
    "WalletGradeChangedData",
    "WalletGradeChangedDataDict",
    "WalletGradeChangedRequest",
    "WalletGradeChangedRequestDict",
    "WebhookDelivery",
    "WebhookDeliveryDict",
    "WebhookEndpoint",
    "WebhookEndpointDict",
    "WebhookEventDescriptor",
    "WebhookEventDescriptorDict",
    "WebhookRetryPolicy",
    "WebhookRetryPolicyDict",
    "WebhookSecretRotation",
    "WebhookSecretRotationDict",
    "WebhookVerification",
    "WebhookVerificationAttempt",
    "WebhookVerificationAttemptDict",
    "WebhookVerificationDict",
    "WhaleDatasetArtifactManifest",
    "WhaleDatasetArtifactManifestDict",
    "WhaleDatasetContinuation",
    "WhaleDatasetContinuationDict",
    "WhaleDatasetFilters",
    "WhaleDatasetFiltersDict",
    "WhaleDatasetGeneration",
    "WhaleDatasetGenerationDict",
    "WhaleDatasetJob",
    "WhaleDatasetJobDict",
    "WhaleTraderSyncedRequest",
    "WhaleTraderSyncedRequestDict",
    "WhaleTradesInsertedRequest",
    "WhaleTradesInsertedRequestDict",
    "YearTotal",
    "YearTotalDict",
]
