
from django.contrib.auth import get_user_model
from rest_framework import serializers

from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed

from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError



User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(
        write_only=True,
        min_length=8
    )

    password2 = serializers.CharField(
        write_only=True
    )

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "password",
            "password2",
            "first_name",
            "last_name",
            "role",
        ]
        read_only_fields = ["id"]

    def validate(self, attrs):

        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({
                "password2": "Passwords do not match."
            })

        return attrs

    def validate_role(self, value):

        if value not in [User.Role.GUEST, User.Role.HOST]:
            raise serializers.ValidationError(
                "Invalid registration role."
            )

        return value

    def create(self, validated_data):

        validated_data.pop("password2")

        password = validated_data.pop("password")

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        return user




class LoginSerializer(serializers.Serializer):


    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        email = attrs.get("email")
        password = attrs.get("password")

        user = authenticate(
            request=self.context.get("request"),
            username=email,
            password=password
        )

        if user is None:
            raise AuthenticationFailed(
                "Invalid email or password."
            )

        if not user.is_active:
            raise AuthenticationFailed(
                "This account is inactive."
            )

        attrs["user"] = user

        return attrs



class LogoutSerializer(serializers.Serializer):

    refresh = serializers.CharField()

    def save(self, **kwargs):

        try:
            refresh_token = RefreshToken(
                self.validated_data["refresh"]
            )

            refresh_token.blacklist()

        except TokenError:
            raise serializers.ValidationError({
                "refresh": "Invalid or expired refresh token."
            })