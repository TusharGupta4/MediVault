from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate

# Serializer for user registration
class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User

        fields = [
            "email",
            "password",
            "role"
        ]

        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):

        user = User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            role=validated_data["role"]
        )

        return user
    
    

# Serializer for user login
class LoginSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):

        user = authenticate(
            email=data["email"],
            password=data["password"]
        )

        if not user:
            raise serializers.ValidationError(
                "Invalid credentials"
            )

        data["user"] = user

        return data
    
# Serializer for returning user details
class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "role"
        ]