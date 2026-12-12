from rest_framework import serializers
from base.models import Task

class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'complete', 'created_at']
        read_only_fields = ['id', 'created_at']