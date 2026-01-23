from djoser import email
import random
from django.core.cache import cache

class ActivationEmail(email.ActivationEmail):
    template_name = 'email/activation.html'

    def get_context_data(self):
        context = super().get_context_data()
        
        user = context.get('user')
        otp = str(random.randint(100000, 999999))
        
        # Store OTP in cache/redis
        cache.set(f"otp:{user.email}", otp, timeout=300) 
        
        context['otp'] = otp
        print(f"\n============================================\n OTP FOR {user.email}: {otp} \n============================================\n")
        return context
