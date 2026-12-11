"""Pydantic schemas and data models for Antigravity Quota Portal."""

from datetime import UTC, datetime
from enum import Enum

from pydantic import BaseModel, Field


class UserStatus(str, Enum):
    ACTIVE = "ACTIVE"
    AUTO_DISABLED = "AUTO_DISABLED"
    MANUALLY_DISABLED = "MANUALLY_DISABLED"


class QuotaRequestStatus(str, Enum):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    CANCELLED = "CANCELLED"


class QuotaRequestDuration(str, Enum):
    TEMPORARY_WEEKLY = "TEMPORARY_WEEKLY"
    PERMANENT = "PERMANENT"


class QuotaRequestReasonCategory(str, Enum):
    SPRINT_DEADLINE = "SPRINT_DEADLINE"
    REFACTORING = "REFACTORING"
    INCIDENT = "INCIDENT"
    ROLE_UPGRADE = "ROLE_UPGRADE"
    OTHER = "OTHER"


class ModelPricing(BaseModel):
    display_name: str
    log_pattern: str
    input_price_per_million: float
    output_price_per_million: float
    cached_price_per_million: float
    estimated_input_ratio: float
    estimated_output_ratio: float
    estimated_cached_ratio: float


DEPRECATED_MODEL_KEYS: set[str] = {
    "gemini-2.5-pro",
    "gemini-2.5-flash",
    "gemini-3.5-flash",
    "gemini-3.6-flash",
}


DEFAULT_MODEL_PRICING: dict[str, ModelPricing] = {
    "gemini-4-neon": ModelPricing(
        display_name="Gemini 4 Neon (Low / Med / High / XHigh)",
        log_pattern="%4%neon%",
        input_price_per_million=3.00,
        output_price_per_million=15.00,
        cached_price_per_million=0.15,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "gemini-4-carbon": ModelPricing(
        display_name="Gemini 4 Carbon (Frontier Planner)",
        log_pattern="%4%carbon%",
        input_price_per_million=2.00,
        output_price_per_million=10.00,
        cached_price_per_million=0.10,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "gemini-4-argon": ModelPricing(
        display_name="Gemini 4 Argon (High / Medium / Low)",
        log_pattern="%4%argon%",
        input_price_per_million=2.00,
        output_price_per_million=10.00,
        cached_price_per_million=0.10,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "gemini-pro-orchestrator": ModelPricing(
        display_name="Gemini Pro Orchestrator (Carbon + Hydrogen)",
        log_pattern="%pro%orchestrator%",
        input_price_per_million=1.75,
        output_price_per_million=8.75,
        cached_price_per_million=0.0875,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "gemini-4-hydrogen": ModelPricing(
        display_name="Gemini 4 Hydrogen (Fast Execution)",
        log_pattern="%4%hydrogen%",
        input_price_per_million=1.50,
        output_price_per_million=7.50,
        cached_price_per_million=0.075,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "claude-opus-5-5": ModelPricing(
        display_name="Anthropic Claude Opus 5.5 / 4.6",
        log_pattern="%claude%opus%",
        input_price_per_million=4.00,
        output_price_per_million=20.00,
        cached_price_per_million=0.20,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "claude-sonnet-5-5": ModelPricing(
        display_name="Anthropic Claude Sonnet 5.5 / 4.6",
        log_pattern="%claude%sonnet%",
        input_price_per_million=2.00,
        output_price_per_million=10.00,
        cached_price_per_million=0.20,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "claude-haiku-4-5": ModelPricing(
        display_name="Anthropic Claude Haiku 4.5",
        log_pattern="%claude%haiku%",
        input_price_per_million=1.00,
        output_price_per_million=5.00,
        cached_price_per_million=0.10,
        estimated_input_ratio=0.75,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.05,
    ),
    "gemini-3-pro": ModelPricing(
        display_name="Gemini 3.1 Pro",
        log_pattern="%3%pro%",
        input_price_per_million=1.25,
        output_price_per_million=5.00,
        cached_price_per_million=0.30,
        estimated_input_ratio=0.70,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.10,
    ),
    "gemini-3.8-flash": ModelPricing(
        display_name="Gemini 3.8 Flash",
        log_pattern="%3.8%flash%",
        input_price_per_million=0.075,
        output_price_per_million=0.30,
        cached_price_per_million=0.01875,
        estimated_input_ratio=0.80,
        estimated_output_ratio=0.15,
        estimated_cached_ratio=0.05,
    ),
    "gemini-3.7-flash": ModelPricing(
        display_name="Gemini 3.7 Flash",
        log_pattern="%3.7%flash%",
        input_price_per_million=0.075,
        output_price_per_million=0.30,
        cached_price_per_million=0.01875,
        estimated_input_ratio=0.80,
        estimated_output_ratio=0.15,
        estimated_cached_ratio=0.05,
    ),
    "default_fallback": ModelPricing(
        display_name="Default Model Fallback",
        log_pattern="default",
        input_price_per_million=0.15,
        output_price_per_million=0.60,
        cached_price_per_million=0.0375,
        estimated_input_ratio=0.75,
        estimated_output_ratio=0.20,
        estimated_cached_ratio=0.05,
    ),
}


class SpendBreakdown(BaseModel):
    input_spend_usd: float = 0.0
    output_spend_usd: float = 0.0
    cached_spend_usd: float = 0.0


class CurrentWeekUsage(BaseModel):
    week_id: str
    total_tokens: int = 0
    total_requests: int = 0
    gross_spend_usd: float = 0.0
    quota_credits_usd: float = 10.00
    remaining_credit_usd: float = 10.00
    net_billable_cost_usd: float = 0.0
    overage_buffer_usd: float = 2.00
    spend_breakdown: SpendBreakdown = Field(default_factory=SpendBreakdown)
    tokens_by_model: dict[str, int] = Field(default_factory=dict)
    spend_by_model: dict[str, float] = Field(default_factory=dict)
    credit_utilization_percentage: float = 0.0
    last_active: datetime | None = None
    window_start_utc: datetime | None = None


class WeeklySnapshot(BaseModel):
    week_id: str
    final_tokens: int
    final_gross_cost_usd: float
    final_quota_credits_usd: float
    final_net_cost_usd: float
    final_status: str
    snapshot_timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))


class QuotaGroupStats(BaseModel):
    member_count: int = 0
    gross_spend_usd: float = 0.0
    total_tokens: int = 0


class QuotaGroup(BaseModel):
    group_id: str
    display_name: str
    description: str = ""
    weekly_quota_usd: float = 10.0
    overage_buffer_usd: float = 2.0
    is_exempt: bool = False
    iam_group_email: str | None = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    member_count: int = 0
    gross_spend_usd: float = 0.0
    total_tokens: int = 0


class User(BaseModel):
    email: str
    group_id: str | None = "business-users"
    status: UserStatus = UserStatus.ACTIVE
    is_exempt: bool = False
    has_custom_quota: bool = False
    custom_quota_usd: float | None = None
    custom_overage_usd: float | None = None
    is_temporary_quota: bool = False
    current_week: CurrentWeekUsage
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))


class QuotaRequest(BaseModel):
    request_id: str
    user_email: str
    current_group_id: str = "business-users"
    current_quota_usd: float = 10.0
    current_spend_usd: float = 0.0
    requested_quota_usd: float = 25.0
    reason_category: QuotaRequestReasonCategory = QuotaRequestReasonCategory.SPRINT_DEADLINE
    justification: str
    duration_needed: QuotaRequestDuration = QuotaRequestDuration.TEMPORARY_WEEKLY
    status: QuotaRequestStatus = QuotaRequestStatus.PENDING
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    reviewed_by: str | None = None
    reviewed_at: datetime | None = None
    admin_note: str | None = None
    approved_quota_usd: float | None = None
    approved_duration: QuotaRequestDuration | None = None
    cooldown_until: datetime | None = None


class AppConfig(BaseModel):
    doc_id: str = "app_config"
    timezone: str = "America/Los_Angeles"
    enabled_group: str = "antigravity-active@example.com"
    disabled_group: str = "antigravity-throttled@example.com"
    default_quota_usd: float = 10.00
    default_overage_usd: float = 2.00
    preset_quotas: list[float] = Field(default_factory=lambda: [10.0, 15.0, 25.0, 50.0, 100.0])
    webhook_alert_url: str = ""
    admin_emails: list[str] = Field(default_factory=lambda: ["admin@example.com"])
    admin_group_email: str = ""
    last_publish_timestamp: datetime | None = None
    models: dict[str, ModelPricing] = Field(default_factory=lambda: DEFAULT_MODEL_PRICING)


class AuditEvent(BaseModel):
    event_id: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    action: str  # e.g., "GROUP_SWAP", "QUOTA_UPDATE", "PUBLISH_TRIGGERED", "STATUS_CHANGE", "USER_PREPROVISION"
    triggered_by: str  # e.g., "SYSTEM_WORKER", "admin@company.com"
    target_user: str | None = None
    details: dict = Field(default_factory=dict)


class CreditPoolStats(BaseModel):
    tier_key: str = "plus"
    tier_name: str = "Gemini Enterprise Plus"
    usage_wtu: int = 0
    limit_wtu: int = 37_500_000
    usage_usd: float = 0.0
    limit_usd: float = 75.00
    utilization_pct: float = 0.0
    window_start_utc: datetime | None = None
    next_reset_utc: datetime | None = None
    last_synced_at: datetime | None = None


class KPIStats(BaseModel):
    active_developers: int = 0
    auto_throttled_developers: int = 0
    manually_locked_developers: int = 0
    exempt_developers: int = 0
    total_tokens_this_week: int = 0
    total_gross_usage_usd: float = 0.0
    total_credits_allocated_usd: float = 0.0
    total_net_overages_usd: float = 0.0
    week_id: str = ""
    credit_pool: CreditPoolStats | None = None


class UserUpdateRequest(BaseModel):
    is_exempt: bool | None = None
    status: UserStatus | None = None
    has_custom_quota: bool | None = None
    custom_quota_usd: float | None = None
    custom_overage_usd: float | None = None
    group_id: str | None = None


class UserCreateRequest(BaseModel):
    email: str
    is_exempt: bool = False
    has_custom_quota: bool = False
    custom_quota_usd: float | None = None
    custom_overage_usd: float | None = None
    group_id: str | None = None


class QuotaGroupCreateRequest(BaseModel):
    group_id: str
    display_name: str
    description: str = ""
    weekly_quota_usd: float = 10.0
    overage_buffer_usd: float = 2.0
    is_exempt: bool = False
    iam_group_email: str | None = None


class QuotaGroupUpdateRequest(BaseModel):
    display_name: str | None = None
    description: str | None = None
    weekly_quota_usd: float | None = None
    overage_buffer_usd: float | None = None
    is_exempt: bool | None = None
    iam_group_email: str | None = None


class QuotaGroupMembersRequest(BaseModel):
    emails: list[str]
    action: str = "add"  # "add", "remove", "replace"
    reset_custom_quota: bool = True


class ConfigUpdateRequest(BaseModel):
    timezone: str | None = None
    enabled_group: str | None = None
    disabled_group: str | None = None
    default_quota_usd: float | None = None
    default_overage_usd: float | None = None
    preset_quotas: list[float] | None = None
    webhook_alert_url: str | None = None


class EvaluationResult(BaseModel):
    evaluated_at: datetime
    week_id: str
    users_evaluated: int
    group_swaps_count: int
    changes: list[dict] = Field(default_factory=list)
    success: bool = True
    error: str | None = None


class QuotaRequestCreate(BaseModel):
    requested_quota_usd: float
    reason_category: QuotaRequestReasonCategory
    justification: str
    duration_needed: QuotaRequestDuration = QuotaRequestDuration.TEMPORARY_WEEKLY
    user_email: str | None = None


class QuotaRequestReview(BaseModel):
    action: str  # "approve" or "reject"
    approved_quota_usd: float | None = None
    approved_duration: QuotaRequestDuration | None = None
    admin_note: str | None = None


class QuotaRequestBulkReview(BaseModel):
    request_ids: list[str]
    action: str  # "approve" or "reject"
    approved_quota_usd: float | None = None
    approved_duration: QuotaRequestDuration | None = None
    admin_note: str | None = None

