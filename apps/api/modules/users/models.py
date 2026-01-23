from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    class Roles(models.TextChoices):
        BUYER = 'buyer', 'Buyer'
        SELLER = 'seller', 'Seller'
        COURIER = 'courier', 'Courier'
        ADMIN = 'admin', 'Admin'

    phone_number = models.CharField(max_length=15, unique=True, help_text="User's phone number")
    role = models.CharField(
        max_length=20, 
        choices=Roles.choices, 
        default=Roles.BUYER,
        help_text="User role in the marketplace"
    )
    is_verified = models.BooleanField(
        default=False,
        help_text="Whether the user has verified their identity/contact info"
    )

    def __str__(self):
        return self.username
