from django.core.cache import cache
from django.contrib.auth import get_user_model
import random

User = get_user_model()

def request_registration(data: dict) -> tuple[bool, str]:
    """
    Stores registration data and OTP in cache.
    Returns (success, message).
    """
    email = data.get('email')
    if not email:
        return False, "Email is required"

    # Check if user already exists
    if User.objects.filter(email=email).exists():
        return False, "User with this email already exists"
        
    if User.objects.filter(username=data.get('username')).exists():
        return False, "User with this username already exists"

    # Generate OTP
    otp = str(random.randint(100000, 999999))
    
    # Store payload + OTP in cache (TTL 5 mins)
    cache_data = {
        'payload': data,
        'otp': otp
    }
    cache.set(f"reg_request:{email}", cache_data, timeout=300)
    
    # Simulate Email Sending (Print to Console)
    print(f"\n============================================\n OTP FOR {email}: {otp} \n============================================\n")
    
    return True, "OTP sent to email"

def verify_and_create_user(email: str, otp: str) -> tuple[bool, str, object]:
    """
    Verifies OTP from cache and creates the user.
    Returns (success, message, user_object_or_none).
    """
    cache_key = f"reg_request:{email}"
    cached_data = cache.get(cache_key)
    
    if not cached_data:
        return False, "Registration session expired or invalid", None
        
    if str(cached_data.get('otp')) != str(otp):
        return False, "Invalid OTP", None
    
    payload = cached_data.get('payload')
    
    # Create User
    try:
        # Handle re_password cleanup if present (though serializer validation usually handles it, raw payload from view might have it)
        if 're_password' in payload:
            payload.pop('re_password')
            
        username = payload.pop('username')
        user_email = payload.pop('email')
        password = payload.pop('password')
        
        user = User.objects.create_user(
            username=username,
            email=user_email,
            password=password,
            **payload
        )
        
        # Mark as verified since they passed OTP
        user.is_verified = True
        user.is_active = True # Or based on business logic
        user.save()
        
        # Clear cache
        cache.delete(cache_key)
        
        return True, "Account activated", user
        
    except Exception as e:
        return False, f"Error creating user: {str(e)}", None
