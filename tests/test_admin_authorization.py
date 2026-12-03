import unittest

from app.admin.authorization import can_manage_user_role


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


if __name__ == "__main__":
    unittest.main()
