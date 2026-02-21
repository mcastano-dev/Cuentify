from dataclasses import dataclass
from typing import Optional

@dataclass
class UserAction:
    action_id: Optional[int] = None
    user_id: int = 0
    action: str = ""
    timestamp: str = ""

    def __post_init__(self):
        if self.user_id <= 0:
            raise ValueError("User ID must be positive")
        if not self.action:
            raise ValueError("Action is required")
        if not self.timestamp:
            raise ValueError("Timestamp is required")