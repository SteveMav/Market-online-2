import pytest
from django.contrib.auth import get_user_model
from django.db.utils import IntegrityError

User = get_user_model()

@pytest.mark.django_db
class TestCustomUserModel:
    def test_create_user_with_required_fields(self):
        """Test creating a user with the new fields exists and works"""
        user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="password123",
            phone_number="+1234567890",
            role="buyer"
        )
        assert user.username == "testuser"
        assert user.email == "test@example.com"
        assert user.phone_number == "+1234567890"
        assert user.role == "buyer"
        assert user.check_password("password123")
        assert user.is_active
        # is_verified should default to False (or we need to check requirements, implicit assumption)
        assert hasattr(user, 'is_verified')
        assert not user.is_verified

    def test_create_superuser(self):
        """Test, superuser creation still works"""
        admin = User.objects.create_superuser(
            username="admin",
            email="admin@example.com",
            password="password123"
        )
        assert admin.is_staff
        assert admin.is_superuser
        assert admin.is_active

    def test_phone_number_is_unique(self):
        """Test phone number uniqueness constraint"""
        User.objects.create_user(
            username="user1",
            phone_number="+1234567890"
        )
        with pytest.raises(IntegrityError):
            User.objects.create_user(
                username="user2",
                phone_number="+1234567890"
            )
