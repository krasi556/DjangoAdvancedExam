from django.contrib.auth import get_user_model, authenticate
from rest_framework import serializers

from accounts.models import Profile

ModelUser = get_user_model()



class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        exclude = ['created_at', 'user', ]
