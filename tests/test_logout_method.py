import unittest
from pathlib import Path

from flask import Flask
from flask_login import LoginManager

from app.auth.routes import auth_bp


class LogoutMethodTests(unittest.TestCase):
    def setUp(self):
        self.app = Flask(__name__)
        self.app.config.update(SECRET_KEY="unit-test-only", LOGIN_DISABLED=True)
        LoginManager(self.app)
        self.app.register_blueprint(auth_bp)

    def test_logout_route_is_post_only(self):
        rule = next(rule for rule in self.app.url_map.iter_rules() if rule.endpoint == "auth.logout")
        self.assertIn("POST", rule.methods)
        self.assertNotIn("GET", rule.methods)

    def test_base_template_submits_logout_with_csrf_token(self):
        template = (Path(__file__).resolve().parents[1] / "app" / "templates" / "base.html").read_text()
        self.assertIn('method="post"', template)
        self.assertIn("{{ csrf_token() }}", template)
        self.assertIn('<form class="inline" method="post"', template)
