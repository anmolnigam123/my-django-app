from django.urls import include, path
from rest_framework import routers
from .views import BlogsViewSet

router=routers.DefaultRouter()
router.register(r'blogs', BlogsViewSet)
urlpatterns = [
    path('', include(router.urls))
]