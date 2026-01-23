import os
import django
import inspect

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from modules.users.serializers import UserCreateSerializer
print("Serializer imported successfully.")

data = {
    "username": "debuguser2",
    "email": "debug2@example.com",
    "password": "StrongPassword123!",
    "re_password": "StrongPassword123!",
    "phone_number": "+243111222444",
    "role": "buyer"
}

serializer = UserCreateSerializer(data=data)
if serializer.is_valid():
    print("Serializer is valid.")
    print(f"Validated Data Keys: {list(serializer.validated_data.keys())}")
    try:
        user = serializer.save()
        print(f"User created: {user}")
    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()
else:
    print(f"Validation Errors: {serializer.errors}")
