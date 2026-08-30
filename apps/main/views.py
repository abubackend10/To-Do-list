from rest_framework import viewsets
from .models import Task
from .serializers import TaskSerializers


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().order_by("-id")
    serializer_class = TaskSerializers
