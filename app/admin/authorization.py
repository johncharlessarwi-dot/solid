"""Authorization rules for privileged account role changes."""


def can_manage_user_role(actor_role, target_role, requested_role):
    """Only a super admin may manage existing or newly assigned super-admin roles."""
    if actor_role == "super_admin":
        return True
    if actor_role != "admin":
        return False
    return target_role != "super_admin" and requested_role != "super_admin"
