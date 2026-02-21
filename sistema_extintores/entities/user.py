from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    user_id: Optional[int] = None
    username: str = ""
    password_hash: str = ""
    role: str = ""

    def __post_init__(self):
        if not self.username:
            raise ValueError("Username is required")
        if not self.password_hash:
            raise ValueError("Password hash is required")
        if not self.role:
            raise ValueError("Role is required")