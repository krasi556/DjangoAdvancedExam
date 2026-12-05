from cloudinary.utils import cloudinary_url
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
        if isinstance(obj.photo, str):
            url, _ = cloudinary_url(obj.photo)
            return url
        return obj.photo.url

    class Meta:
        model = Employee
        fields = '__all__'

