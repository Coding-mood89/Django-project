from django.urls import path
from . import views

app_name = 'onlinecourse'

urlpatterns = [
    # ... (your existing paths like index and course_details should be here) ...
    
    # Path for submitting the exam
    path('<int:course_id>/submit/', views.submit, name='submit'),
    
    # Path for showing the exam results (requires course_id and submission_id)
    path('<int:course_id>/submission/<int:submission_id>/result/', views.show_exam_result, name='show_exam_result'),
]