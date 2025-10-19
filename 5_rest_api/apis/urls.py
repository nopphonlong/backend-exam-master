from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apis.views import SchoolViewSet,ClassroomViewSet,TeacherViewSet,StudentViewSet

router = DefaultRouter()

# api_v1_urls = (router.urls, 'v1')


router.register(r'schools', SchoolViewSet, basename='school')
router.register(r'classrooms', ClassroomViewSet, basename='classroom')
router.register(r'teacher', TeacherViewSet, basename='teacher')
router.register(r'student', StudentViewSet, basename='student')

urlpatterns = [
    path('v1/', include(router.urls))
]
