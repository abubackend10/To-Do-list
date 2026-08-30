from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import TaskViewSet

# trailing_slash=False говорит роутеру НЕ ставить / в конце ссылок
router = DefaultRouter(trailing_slash=False)
router.register(r"tasks", TaskViewSet, basename="task")

urlpatterns = [
    path("", include(router.urls)),
]