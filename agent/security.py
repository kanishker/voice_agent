from dataclasses import dataclass
from enum import Enum


class Role(str, Enum):
    GUEST = "guest"
    USER = "user"
    ADMIN = "admin"


class Action(str, Enum):
    VIEW_TASKS = "view_tasks"
    CREATE_TASK = "create_task"
    DELETE_TASK = "delete_task"
    VIEW_ADMIN_REPORT = "view_admin_report"


@dataclass(frozen=True)
class Principal:
    user_id: str
    role: Role


@dataclass(frozen=True)
class AuthorizationDecision:
    allowed: bool
    reason: str


# Application-controlled permission policy
ROLE_PERMISSIONS = {
    Role.GUEST: set(),

    Role.USER: {
        Action.VIEW_TASKS,
        Action.CREATE_TASK,
        Action.DELETE_TASK,
    },

    Role.ADMIN: {
        Action.VIEW_TASKS,
        Action.CREATE_TASK,
        Action.DELETE_TASK,
        Action.VIEW_ADMIN_REPORT,
    },
}


def authorize(
    principal: Principal,
    action: Action
) -> AuthorizationDecision:

    allowed_actions = ROLE_PERMISSIONS.get(
        principal.role,
        set()
    )

    if action not in allowed_actions:
        return AuthorizationDecision(
            allowed=False,
            reason=(
                f"Role '{principal.role.value}' "
                f"is not permitted to perform "
                f"'{action.value}'"
            )
        )

    return AuthorizationDecision(
        allowed=True,
        reason="Permission granted"
    )