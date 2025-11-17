from .models import User
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.tokens import RefreshToken

# =========================
# Registration Serializer
# =========================
class RegisterationSerializers(serializers.ModelSerializer):
    # Extra field for confirming password (not saved in DB)
    confirmPassword = serializers.CharField(write_only=True)
    
    class Meta:
        model = User  # Model to serialize
        fields = [
            "fullName",
            "email",
            "username",
            "mobile",
            "password",
            "confirmPassword",
        ]
        extra_kwargs = {
            # Make password write-only so it won't appear in API responses
            "password": {"write_only": True},
        }

    def validate(self, data):
        """
        Custom validation logic:
        - Ensure password and confirmPassword match
        - Validate password strength using Django's built-in validator
        """
        if data["password"] != data["confirmPassword"]:
            raise serializers.ValidationError(
                {"confirmPassword": "Passwords do not match."}
            )

        # Validate password strength (length, complexity, etc.)
        validate_password(data["password"])
        return data

    def create(self, validated_data):
        """
        Create a new user instance after validation:
        - Remove confirmPassword (not part of User model)
        - Use Django's create_user to hash the password automatically
        """
        validated_data.pop("confirmPassword")

        user = User.objects.create_user(
            fullName=validated_data["fullName"],
            email=validated_data["email"],
            username=validated_data["username"],
            mobile=validated_data["mobile"],
            password=validated_data["password"],
        )
        return user


# =========================
# Login Serializer
# =========================
class LoginSerializer(serializers.Serializer):
    # Input fields for login
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)  # Don't return password

    def validate(self, data):
        """
        Custom login validation:
        - Authenticate user credentials
        - Raise error if invalid
        - Generate JWT tokens if valid
        """
        username = data.get("username")
        password = data.get("password")

        # Authenticate using Django's built-in method
        user = authenticate(username=username, password=password)

        if not user:
            # Raise error if username/password is invalid
            raise AuthenticationFailed("Invalid username or password")

        # Generate JWT tokens for authenticated user
        refresh = RefreshToken.for_user(user)

        # Return data including tokens and user info
        return {
            "refresh": str(refresh),             # Refresh token
            "access": str(refresh.access_token), # Access token
            "username": user.username,
            "email": user.email,
        }
