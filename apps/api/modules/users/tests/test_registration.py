import pytest
from rest_framework.test import APIClient
from django.contrib.auth import get_user_model

User = get_user_model()

@pytest.mark.django_db
class TestUserRegistration:
    def setup_method(self):
        self.client = APIClient()
        self.register_url = "/api/v1/auth/users/"

    def test_registration_creates_inactive_user(self):
        """Test that registration creates an inactive user pending verification"""
        payload = {
            "username": "buyer1",
            "email": "buyer@example.com",
            "password": "StrongPassword123!",
            "re_password": "StrongPassword123!",
            "phone_number": "+243812345678",
            "role": "buyer"
        }
        response = self.client.post(self.register_url, payload)
        
        # If API not implemented, this might be 404
        assert response.status_code == 201, f"Expected 201, got {response.status_code}: {response.content}"
        
        user = User.objects.get(email="buyer@example.com")
        # We expect user to be inactive (auth system default for pending activation)
        # OR is_verified=False depending on logic.
        # Story says: "My account status changes to "Active" ... When I enter the correct OTP"
        # So initially inactive.
        assert not user.is_active  
        assert not user.is_verified
        assert user.phone_number == "+243812345678"

    def test_registration_fails_duplicate_phone(self):
        User.objects.create_user(
            username="existing", 
            email="existing@example.com", 
            password="pwd", 
            phone_number="+243812345678"
        )
        
        payload = {
            "username": "buyer2",
            "email": "buyer2@example.com",
            "password": "password123",
            "phone_number": "+243812345678", # Duplicate
            "role": "buyer"
        }
        response = self.client.post(self.register_url, payload)
        assert response.status_code == 400
