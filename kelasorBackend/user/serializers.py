from rest_framework.serializers import ModelSerializer, StringRelatedField, Serializer
from user.models import User
from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class UserProfileSerializer(ModelSerializer):
    phone = StringRelatedField()
    first_name = StringRelatedField()
    last_name = StringRelatedField()
    role = StringRelatedField()
    class Meta:
        model = User
        fields = ['phone', 'first_name', 'last_name', 'role']
        read_only_fields = ['phone', 'role']





class UserSerializer(ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True)    
    class Meta:
        model = User
        fields = ["phone", "first_name","last_name",
                "national_code", "gender", "role", "password", "password2"]


    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password":"passwords do not match"})
        return attrs


    def create(self, validated_data):
        validated_data.pop("password2")
        user = User.objects.create_user(**validated_data)
        return user    




class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            refresh = RefreshToken.for_user(user)
            return {
                "access":str(refresh.access_token),
                "refresh":str(refresh),
                "username":user.username
            }  
        raise serializers.ValidationError("username is incorrect or password not match!")






class UserListSerializer(ModelSerializer):
    phone = StringRelatedField()
    first_name = StringRelatedField()
    last_name = StringRelatedField()
    role = StringRelatedField()
    class Meta:
        model = User
        fields = ['phone', 'first_name', 'last_name', 'role', 'is_active', 'is_staff']
        read_only_fields = ['phone', 'role']


class SendOTPSerializer(Serializer):
    phone = serializers.CharField(max_length=11)

class VerifyOTPSerializer(Serializer):
    phone = serializers.CharField(max_length=11)
    code = serializers.CharField(max_length=6)

class LoginSerializer(Serializer):
    phone = serializers.CharField()
    password = serializers.CharField()

class SetPasswordSerializer(Serializer):
    password = serializers.CharField(write_only=True, min_length=6)
    confirm_password = serializers.CharField(write_only=True, min_length=6)

    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("Passwords do not match.")
        return data

    def save(self, user):
        user.set_password(self.validated_data['password'])
        user.save()
        return user