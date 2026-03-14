from rest_framework import serializers

from django.contrib.auth.models import User

from api.models import Task

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields =["id","username","password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


#model serializer

class TaskSerializer(serializers.ModelSerializer):

    class Meta:

        model =Task

        fields ="__all__"

        read_only_fields =["id","owner"]

    def create(self, validated_data):
        return Task.objects.create(**validated_data)