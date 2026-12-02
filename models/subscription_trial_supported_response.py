from .common import CamelModel


class SubscriptionTrialSupportedResponse(CamelModel):
    trial_supported: bool
    max_trial_period_days: int
    min_trial_amount: float