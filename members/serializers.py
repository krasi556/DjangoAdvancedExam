from rest_framework import serializers
from accounts.models import Profile
from employees.models import Employee


class RegisterVip(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'
        read_only_fields = ['user', 'profile_pic', 'bio', ]


class EmployeeWriteSerialize(serializers.ModelSerializer):
    photo = serializers.ImageField(required=False)

    def get_photo(self, obj):
        if obj.photo:
            return obj.photo.url
        return None

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)

    def validate(self, attrs):
        first_name = attrs.get('first_name', getattr(self.instance, 'first_name', ''))
        last_name = attrs.get('last_name', getattr(self.instance, 'last_name', ''))
        if first_name == last_name:
            raise serializers.ValidationError('Names must be different.')

        bio = attrs.get('bio', getattr(self.instance, 'bio', ''))
        if len(bio) <= 10:
            raise serializers.ValidationError('Bio must be longer than 10 characters.')
        return attrs

    class Meta:
        model = Employee
        exclude = ['user']
