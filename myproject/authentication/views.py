from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .serializers import RegisterSerializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework import status
from django.contrib.auth.models import User



def get_token_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh' : str(refresh) ,
        'access' : str(refresh.access_token)
    }


# Register 

@api_view(['POST'])
def register_user(request):
    serializer = RegisterSerializers(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User registered successfully"}, status= status.HTTP_201_CREATED)
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def login_user(request):
    print("REQUEST DATA:", request.data)

    # Accept either username or email from the client
    identifier = request.data.get('username') or request.data.get('email')
    password = request.data.get('password')

    if not identifier or not password:
        return Response(
            {
                'error': 'username/email and password are required',
                'received': request.data
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # First, try to find user by username or email
    try:
        if '@' in identifier:
            # Treat as email
            user_obj = User.objects.get(email=identifier)
        else:
            # Treat as username
            user_obj = User.objects.get(username=identifier)
    except User.DoesNotExist:
        return Response(
            {'error': 'Invalid username/email or password'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Check password
    if not user_obj.check_password(password):
        return Response(
            {'error': 'Invalid username/email or password'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Generate tokens
    tokens = get_token_for_user(user_obj)

    return Response({
        'message': 'Login successful',
        'token': tokens
    }, status=status.HTTP_200_OK)






@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):
    user = request.user
    return Response({
        "username": user.username,
        "email": user.email,
    })

