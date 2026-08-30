from rest_framework import serializers
from .models import Task

class TaskSerializers(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "is_completed"]
        read_only_fields = ["id", "is_completed"]
