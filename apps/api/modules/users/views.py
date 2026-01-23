from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiTypes
from .services import verify_and_create_user, request_registration
from .serializers import UserCreateSerializer
from rest_framework_simplejwt.tokens import RefreshToken

class RegistrationRequestView(APIView):
    permission_classes = [AllowAny]
    
    @extend_schema(
        summary="Request user registration (Step 1)",
        request=UserCreateSerializer,
        responses={
            200: {'type': 'object', 'properties': {'message': {'type': 'string'}}},
            400: {'type': 'object', 'properties': {'error': {'type': 'string'}}}
        }
    )
    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)
        if serializer.is_valid():
            # Pass validated data to service (as dict)
            # We use serializer.data or serializer.validated_data
            # validated_data is better as it has cleaned types
            success, message = request_registration(serializer.validated_data)
            
            if success:
                return Response({'message': message}, status=status.HTTP_200_OK)
            return Response({'error': message}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ActivationView(APIView):
    permission_classes = [AllowAny]
    @extend_schema(
        summary="Verify OTP and Create User (Step 2)",
        request={
            'application/json': {
                'type': 'object',
                'properties': {
                    'email': {'type': 'string', 'format': 'email'},
                    'otp': {'type': 'string'}
                },
                'required': ['email', 'otp']
            }
        },
        responses={
            201: {'type': 'object', 'properties': {
                'message': {'type': 'string'},
                'access': {'type': 'string'},
                'refresh': {'type': 'string'}
            }},
            400: {'type': 'object', 'properties': {'error': {'type': 'string'}}},
            404: {'type': 'object', 'properties': {'error': {'type': 'string'}}}
        }
    )
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        
        if not email or not otp:
            return Response({'error': 'Email and OTP are required'}, status=status.HTTP_400_BAD_REQUEST)
        
        success, message, user = verify_and_create_user(email, otp)
        
        if success and user:
             # Generate JWT
             refresh = RefreshToken.for_user(user)
             return Response({
                 'message': message,
                 'refresh': str(refresh),
                 'access': str(refresh.access_token)
             }, status=status.HTTP_201_CREATED)
        else:
             if message == 'User not found': # Shouldn't happen in this flow usually unless cache expired
                 return Response({'error': message}, status=status.HTTP_404_NOT_FOUND)
             return Response({'error': message}, status=status.HTTP_400_BAD_REQUEST)
