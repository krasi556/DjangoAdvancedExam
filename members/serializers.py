from cloudinary.utils import cloudinary_url
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from rest_framework.exceptions import ValidationError
from rest_framework import serializers
from rest_framework.validators import UniqueValidator

from accounts.models import Profile
from accounts.serializers import UserSerializer
from employees.models import Employee

UserModel = get_user_model()

"""
WILL WORK ON THE REST IF I EVER GOT TIME FOR THAT, TO MAKE AN ADVANCED USER/EMPLOYEE API

"""

class RegisterVip(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        read_only_fields = ['user', 'profile_pic', 'bio', ]

#
# class UserWriteSerialize(serializers.ModelSerializer):
#     id = serializers.IntegerField(
#         required=False,
#         write_only=True,
#         label='Existing user ID',
#         help_text='Enter and Existing User ID to create new employee to this ID. Leave empty when creating new')
#
#     def validate(self, attrs):
#         request = self.context.get('request')
#         method = request.method
#         if method in ('PUT', 'PATCH'):
#             return attrs
#         find_user_id = self.parent.initial_data.get('user', {})
#         user_id = find_user_id.get('id') or attrs.pop('id', None)
#         if user_id is not None:
#             try:
#                 user_id = int(user_id)
#             except (ValueError, TypeError):
#                 raise ValidationError({'user': 'must be a number'})
#             try:
#                 attrs['user_instance'] = UserModel.objects.get(pk=user_id)
#             except UserModel.DoesNotExist:
#                 raise ValidationError("doesnt exist")
#         elif not attrs.get('password'):
#             raise ValidationError({'password': 'Password is required when creating a new user.'})
#         elif not attrs.get('username'):
#             raise ValidationError({'username': 'username is required when creating a new user.'})
#         if user_id is None:
#             try:
#                 username = attrs.get('username')
#                 email = attrs.get('email')
#                 if UserModel.objects.filter(username=username):
#                     raise ValidationError(
#                         {
#                             'username': 'Username already in use!'
#                         }
#                     )
#                 if email and UserModel.objects.filter(email=email):
#                     raise ValidationError({
#                         'email': 'Email already in use!'
#                     })
#                 new_user = UserModel(
#                     username=username,
#                     email=email
#                 )
#                 validate_password(attrs.get('password'), user=new_user)
#             except DjangoValidationError as exc:
#                 raise serializers.ValidationError({'password': exc.messages})
#
#         return attrs
#
#
#     def create(self, validated_data):
#         user = validated_data.pop('user_instance', None)
#         if user is None:
#             password = validated_data.pop('password', None)
#             user = UserModel(**validated_data)
#             user.set_password(password)
#             user.save()
#         return user
#
#     def update(self, instance, validated_data):
#         password = validated_data.pop('password', None)
#         for attri, value in validated_data.items():
#             setattr(instance, attri, value)
#         if password:
#             instance.set_password(password)
#
#         instance.save()
#         return instance
#
#     class Meta:
#         model = UserModel
#         fields = ['id', 'username', 'email', 'password']
#         extra_kwargs = {
#             'email': {
#                 'required': False,
#                 'help_text': 'Required only when creating a new User Account!',
#                 'label': 'Email', },
#             'username': {
#                 'required': False,
#                 'label': 'Username',
#                 'help_text': 'Required only when creating a new User Account!'},
#             'password': {
#                 'required': False,
#                 'write_only': True,
#                 'help_text': 'Required only when creating a new User Account!',
#                 'label': 'Password'
#             }
#         }


class EmployeeWriteSerialize(serializers.ModelSerializer):

    photo = serializers.SerializerMethodField()

    def get_photo(self, obj):
        if isinstance(obj.photo, str):
            url, _ = cloudinary_url(obj.photo)
            return url
        return obj.photo.url

    # @transaction.atomic
    # def create(self, validated_data):
    #     current_skills = validated_data.pop('skills', [])
    #     user_data = validated_data.pop('user', None)
    #     user = self.fields['user'].create(user_data) if user_data else None
    #     employee = Employee.objects.create(user=user, **validated_data)
    #     if current_skills:
    #         employee.skills.set(current_skills)
    #     return employee
    #
    # def update(self, instance, validated_data):
    #     user_data = validated_data.pop('user', None)
    #     if instance.user is not None:
    #         self.fields['user'].update(instance.user, user_data)
    #     else:
    #         new_user = self.fields['user'].create(user_data)
    #         instance.user = new_user
    #     instance.save()
    #     return super().update(instance, validated_data)

    class Meta:
        model = Employee
        fields = '__all__'


class CasualEmployee(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
