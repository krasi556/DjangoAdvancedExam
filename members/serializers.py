from rest_framework import serializers
from accounts.models import Profile
from employees.models import Employee

class RegisterVip(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        read_only_fields = ['user', 'profile_pic', 'bio', ]


class EmployeeWriteSerialize(serializers.ModelSerializer):

    photo = serializers.SerializerMethodField()

    def get_photo(self, obj):
        if obj.photo:
            return obj.photo.url
        return None

    class Meta:
        model = Employee
        fields = '__all__'

