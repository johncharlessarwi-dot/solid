"""Authorization rules for privileged account role changes."""


def can_manage_user_role(actor_role, target_role, requested_role):
    """Only a super admin may manage existing or newly assigned super-admin roles."""
    if actor_role == "super_admin":
        return True
    if actor_role != "admin":
        return False
    return target_role != "super_admin" and requested_role != "super_admin"


def would_remove_last_active_super_admin(
    target_role, target_is_active, requested_role, requested_is_active, active_super_admin_count
):
    """Prevent an account update from leaving the system without an active super admin."""
    if (
        target_role != "super_admin"
        or not target_is_active
        or requested_role == "super_admin" and requested_is_active
    ):
        return False
    return active_super_admin_count <= 1
