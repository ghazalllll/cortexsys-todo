from rest_framework import serializers
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    class Meta:
        model = User
        fields = ["username","email","password"]
    def create(self, v):
        u = User(username=v["username"], email=v["email"])
        u.set_password(v["password"]); u.save(); return u

class UserOut(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id","username","email","date_joined"]
