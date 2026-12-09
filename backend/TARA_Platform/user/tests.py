from datetime import timedelta
from django.test import TestCase
from django.utils import timezone

from .models import User


class UserModelTestCase(TestCase):
    """Unit tests for the custom User model."""

    def setUp(self):
        self.user = User.objects.create_user(
            username="agent_test",
            email="agent@example.com",
            password="securepassword123",
            full_name="Test Agent",
        )

    def test_user_defaults_and_str(self):
        self.assertEqual(str(self.user), "agent_test")
        self.assertEqual(self.user.role, "AGENCY_AGENT")
        self.assertFalse(self.user.is_onboarded)

    def test_update_reset_password_token_sets_valid_token(self):
        self.user.update_reset_password_token("token-123")
        self.assertEqual(self.user.reset_password_token, "token-123")
        self.assertIsNotNone(self.user.reset_password_token_created_at)
        self.assertFalse(self.user.has_reset_password_token_expired)

    def test_reset_password_token_expired_after_30_minutes(self):
        self.user.reset_password_token = "old-token"
        self.user.reset_password_token_created_at = timezone.now() - timedelta(minutes=31)
        self.user.save()
        self.assertTrue(self.user.has_reset_password_token_expired)
