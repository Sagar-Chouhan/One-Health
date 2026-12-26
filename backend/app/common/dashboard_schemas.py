"""Dashboard response contracts shared by supervisor and district portals."""
from pydantic import BaseModel

class TeamSummary(BaseModel):
    team_total: int
    pending_approvals: int
    active_count: int
    suspended_count: int
    inactive_count: int
    rejected_count: int
    awaiting_verification: int
    total_visits: int
    alerts_generated: int
    open_alerts: int
    own_open_alerts: int = 0
    received_alerts: int = 0
    unseen_received_alerts: int = 0
    referrals: int
    referrals_followup: int
    samples: int
    awareness: int
    trainings_imparted: int
    trainings_attended: int
    meetings: int
    success_stories: int


class TeamActivity(BaseModel):
    events: int = 0
    referrals: int = 0
    samples: int = 0
    awareness: int = 0
    imparted: int = 0
    attended: int = 0
