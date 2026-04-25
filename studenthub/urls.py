from django.contrib import admin
from django.urls import path
from  std1 import views
from std1.views import welcome
from std1.views import student_list
from std1.views import students_post
from std1.views import student_list
from std1.views import single_list
from std1.views import update_student
from std1.views import delete_student

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.welcome, name='home'),
    path('welcome/', welcome, name='welcome'),
    path('student/', student_list, name='student'),
    path('students_post/', students_post, name='students_post'),
    path('students_list/', student_list, name='student_list'),
    path('single_list/<int:id>/', single_list, name='single_list'),
    path('update_student/<int:id>/', update_student, name='update_student'),
    path('delete_student/<int:id>/', delete_student, name='delete_student'),
]