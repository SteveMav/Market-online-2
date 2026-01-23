import pytest
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model
from django.core.cache import cache

User = get_user_model()

@pytest.mark.django_db
class TestActivation:
    def setup_method(self):
        self.client = APIClient()
        self.url = "/api/v1/auth/users/activation/"
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="StrongPassword123!",
            is_active=False
        )

    def test_activate_with_valid_otp(self):
        """Test activation with correct OTP activates user"""
        # Set OTP in cache manually (simulating the email sending part)
        cache.set(f"otp:{self.user.email}", "123456", 300)
        
        payload = {
            "email": self.user.email,
            "otp": "123456"
        }
        response = self.client.post(self.url, payload)
        # Djoser returns 204 No Content for success usually. 
        # But we are making custom view, so we decide. 200 or 204.
        # Let's verify status code is success (2xx)
        assert response.status_code in [200, 204], f"Values: {response.content}"
        
        self.user.refresh_from_db()
        assert self.user.is_active
        # assert self.user.is_verified # We decided this field exists

    def test_activate_with_invalid_otp(self):
        cache.set(f"otp:{self.user.email}", "123456", 300)
        payload = {
            "email": self.user.email,
            "otp": "000000"
        }
        response = self.client.post(self.url, payload)
        assert response.status_code == 400
        
        self.user.refresh_from_db()
        assert not self.user.is_active
