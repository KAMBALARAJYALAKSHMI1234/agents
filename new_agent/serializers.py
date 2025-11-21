from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from .models import Agent

class AgentSerializer(serializers.ModelSerializer):
    # make password write-only so it never leaks in response
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = Agent
        fields = [
            "agent_id",
            "name",
            "internal_emp_id",
            "designation",
            "country_code",
            "mobile_no",
            "email",
            "password",
            "unique_code",
            "remarks",
            "created_at",
            "updated_at",
            "is_active",
            "admin_user",
        ]
        read_only_fields = ["agent_id", "created_at", "updated_at"]

    def create(self, validated_data):
        pwd = validated_data.pop("password")
        validated_data["password"] = make_password(pwd)
        agent = Agent.objects.create(**validated_data)
        return agent

    def update(self, instance, validated_data):
        # If password provided, hash it; if not provided, keep existing password
        pwd = validated_data.pop("password", None)
        if pwd:
            instance.password = make_password(pwd)

        # update other fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
