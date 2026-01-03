from django.urls import path
from .views import add_student, list_students, update_student, delete_student

urlpatterns = [
    path('add/', add_student, name='add'),
    path('', list_students, name='list'),
    path('update/<int:id>/', update_student, name='update'),
    path('delete/<int:id>/', delete_student, name='delete'),
]
