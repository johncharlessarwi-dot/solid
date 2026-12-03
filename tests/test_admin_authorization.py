import unittest

from app.admin.authorization import can_manage_user_role, would_remove_last_active_super_admin


class SuperAdminRoleAuthorizationTests(unittest.TestCase):
    def test_super_admin_can_manage_all_account_roles(self):
        self.assertTrue(can_manage_user_role("super_admin", "customer", "super_admin"))
        self.assertTrue(can_manage_user_role("super_admin", "super_admin", "admin"))

    def test_admin_cannot_promote_any_account_to_super_admin(self):
        self.assertFalse(can_manage_user_role("admin", "customer", "super_admin"))
        self.assertFalse(can_manage_user_role("admin", "admin", "super_admin"))

    def test_admin_cannot_edit_existing_super_admin_account(self):
        self.assertFalse(can_manage_user_role("admin", "super_admin", "admin"))
        self.assertFalse(can_manage_user_role("admin", "super_admin", "super_admin"))

    def test_admin_can_manage_non_super_admin_roles(self):
        self.assertTrue(can_manage_user_role("admin", "customer", "service_officer"))
        self.assertTrue(can_manage_user_role("admin", "accountant", "admin"))

    def test_other_roles_cannot_manage_user_roles(self):
        self.assertFalse(can_manage_user_role("service_officer", "customer", "customer"))
        self.assertFalse(can_manage_user_role("customer", "customer", "admin"))


    def test_allows_demoting_super_admin_when_another_active_super_admin_remains(self):
        self.assertFalse(would_remove_last_active_super_admin("super_admin", True, "admin", True, 2))

    def test_blocks_demoting_or_deactivating_the_last_active_super_admin(self):
        self.assertTrue(would_remove_last_active_super_admin("super_admin", True, "admin", True, 1))
        self.assertTrue(would_remove_last_active_super_admin("super_admin", True, "super_admin", False, 1))

    def test_allows_non_super_admin_updates_and_inactive_super_admin_updates(self):
        self.assertFalse(would_remove_last_active_super_admin("customer", True, "admin", True, 0))
        self.assertFalse(would_remove_last_active_super_admin("super_admin", False, "admin", False, 0))


if __name__ == "__main__":
    unittest.main()
