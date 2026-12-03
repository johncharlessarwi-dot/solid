import unittest

from flask import Flask
from werkzeug.datastructures import MultiDict

from app.auth.forms import ProfileForm, RegisterForm


class CustomerPhoneFormTests(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config.update(SECRET_KEY="test-only-secret", WTF_CSRF_ENABLED=False)

    def test_profile_form_normalizes_local_tanzanian_mobile(self):
        with self.app.test_request_context("/"):
            form = ProfileForm(formdata=MultiDict({"name": "John Sarwi", "phone": "0698 170 989"}))
            self.assertTrue(form.validate())
            self.assertEqual(form.phone.data, "+255698170989")

    def test_registration_form_normalizes_country_code_mobile(self):
        with self.app.test_request_context("/"):
            form = RegisterForm(formdata=MultiDict({
                "name": "John Sarwi",
                "email": "john@example.com",
                "phone": "+255-698-170-989",
                "password": "a-strong-test-password",
                "confirm_password": "a-strong-test-password",
            }))
            self.assertTrue(form.validate())
            self.assertEqual(form.phone.data, "+255698170989")

    def test_rejects_invalid_tanzanian_mobile_when_provided(self):
        with self.app.test_request_context("/"):
            form = ProfileForm(formdata=MultiDict({"name": "John Sarwi", "phone": "12345"}))
            self.assertFalse(form.validate())
            self.assertTrue(form.phone.errors)

    def test_keeps_phone_optional(self):
        with self.app.test_request_context("/"):
            form = ProfileForm(formdata=MultiDict({"name": "John Sarwi", "phone": ""}))
            self.assertTrue(form.validate())
            self.assertEqual(form.phone.data, "")


if __name__ == "__main__":
    unittest.main()
