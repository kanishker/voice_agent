from agent.security import (
    Role,
    Action,
    Principal,
    authorize,
)


def test_guest_cannot_view_tasks():
    principal = Principal(
        user_id="guest-001",
        role=Role.GUEST
    )

    decision = authorize(
        principal,
        Action.VIEW_TASKS
    )

    assert decision.allowed is False


def test_user_can_create_tasks():
    principal = Principal(
        user_id="user-001",
        role=Role.USER
    )

    decision = authorize(
        principal,
        Action.CREATE_TASK
    )

    assert decision.allowed is True


def test_user_cannot_view_admin_report():
    principal = Principal(
        user_id="user-001",
        role=Role.USER
    )

    decision = authorize(
        principal,
        Action.VIEW_ADMIN_REPORT
    )

    assert decision.allowed is False


def test_admin_can_view_admin_report():
    principal = Principal(
        user_id="admin-001",
        role=Role.ADMIN
    )

    decision = authorize(
        principal,
        Action.VIEW_ADMIN_REPORT
    )

    assert decision.allowed is True