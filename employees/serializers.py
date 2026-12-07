from django.contrib.auth import get_user_model

from rest_framework import serializers

from accounts.serializers import ProfileSerializer
from employees.models import Employee

UserModel = get_user_model()


class EmployeeSerializer(serializers.ModelSerializer):
    user = ProfileSerializer(read_only=True)
    photo = serializers.ImageField(read_only=True)

    def get_photo(self, obj):
        if obj.photo:
            return obj.photo.url
        return None

    class Meta:
        model = Employee
        fields = '__all__'
