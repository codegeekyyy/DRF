from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('employees', views.EmployeeViewSet, basename='employee')
router.register('students', views.StudentsViewSet, basename='students')

urlpatterns = [
    # path('students/', views.studentsView.as_view()),
    # path('students/<int:pk>/', views.StudentDetail.as_view(), name='student-detail'),

    # path('employees/', views.EmployeeView.as_view()),
    # path('employees/<int:pk>/', views.EmployeeDetail.as_view(), name='employee-detail'),
    path('', include(router.urls)),

    path('blogs/', views.BlogView.as_view()),
    path('comments/', views.CommentView.as_view()),

    path('blogs/<int:pk>/', views.BlogDetail.as_view()),
    path('comments/<int:pk>/', views.CommentDetail.as_view())
]

