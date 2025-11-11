from django.urls import path
from . import views
from django.contrib.auth.views import LoginView

urlpatterns=[
    path('', views.index, name=""),
    path('admin_dashboard', views.admin_dashboard_view, name="admin_dashboard"),
    # path('adminclick', views.adminclick_view),
    # path('adminlogin', LoginView.as_view(template_name='exam/adminlogin.html'),name='adminlogin'),
    # path('admin-dashboard', views.admin_dashboard_view,name='admin-dashboard'),
    path('admin-teacher', views.admin_teacher_view,name='admin-teacher'),
    path('admin-view-teacher', views.admin_view_teacher_view,name='admin-view-teacher'),
    path('update-teacher/<int:pk>', views.update_teacher_view,name='update-teacher'),
    path('delete-teacher/<int:pk>', views.delete_teacher_view,name='delete-teacher'),
    # path('admin-view-pending-teacher', views.admin_view_pending_teacher_view,name='admin-view-pending-teacher'),
    # path('admin-view-teacher-salary', views.admin_view_teacher_salary_view,name='admin-view-teacher-salary'),
    # path('approve-teacher/<int:pk>', views.approve_teacher_view,name='approve-teacher'),
    # path('reject-teacher/<int:pk>', views.reject_teacher_view,name='reject-teacher'),

    path('admin-student', views.admin_student_view,name='admin-student'),
    path('admin-view-student', views.admin_view_student_view,name='admin-view-student'),
    path('admin_add_student', views.admin_add_student,name='admin_add_student'),
    path('update_student/<int:pk>', views.update_student_view,name='update_student'),
    path('delete_student/<int:pk>', views.delete_student_view,name='delete_student'),
    # path('admin-view-student-marks', views.admin_view_student_marks_view,name='admin-view-student-marks'),
    # path('admin-view-marks/<int:pk>', views.admin_view_marks_view,name='admin-view-marks'),
    # path('admin-check-marks/<int:pk>', views.admin_check_marks_view,name='admin-check-marks'),
    # path('update-student/<int:pk>', views.update_student_view,name='update-student'),
    # path('delete-student/<int:pk>', views.delete_student_view,name='delete-student'),

    path('admin-course', views.admin_course_view,name='admin-course'),
    path('admin-add-course', views.admin_add_course_view,name='admin-add-course'),
    path('admin-view-course', views.admin_view_course_view,name='admin-view-course'),
    path('delete-course/<int:pk>', views.delete_course_view,name='delete-course'),

    path('admin-question', views.admin_question_view,name='admin-question'),
    # path('admin-add-question', views.admin_add_question_view,name='admin-add-question'),
    path('admin-view-question', views.admin_view_question_view,name='admin-view-question'),
    # path('view-question/<int:pk>', views.view_question_view,name='view-question'),
    # path('delete-question/<int:pk>', views.delete_question_view,name='delete-question'),






# path('teacherclick', views.teacherclick_view),
# path('teacherlogin', LoginView.as_view(template_name='teacher/teacherlogin.html'),name='teacherlogin'),
path('teachersignup', views.teacher_signup_view,name='teachersignup'),
path('teacher-dashboard', views.teacher_dashboard_view,name='teacher-dashboard'),
path('teacherlogin', views.teacher_login_view,name='teacherlogin'),
path('teacher-exam', views.teacher_exam_view,name='teacher-exam'),
path('teacher-add-exam', views.teacher_add_exam_view,name='teacher-add-exam'),
path('teacher-view-exam', views.teacher_view_exam_view,name='teacher-view-exam'),
# path('delete-exam/<int:pk>', views.delete_exam_view,name='delete-exam'),


# path('teacher-question', views.teacher_question_view,name='teacher-question'),
path('teacher-add-question', views.teacher_add_question_view,name='teacher-add-question'),
# path('teacher-view-question', views.teacher_view_question_view,name='teacher-view-question'),
# path('see-question/<int:pk>', views.see_question_view,name='see-question'),
path('remove-question/<int:pk>', views.remove_question_view,name='remove-question'),


#student
path('studentlogin',  views.studentlogin, name='studentlogin'),



# path('studentclick', views.studentclick_view),
# path('studentlogin', LoginView.as_view(template_name='student/studentlogin.html'),name='studentlogin'),
# path('studentsignup', views.student_signup_view,name='studentsignup'),
path('student-dashboard', views.student_dashboard_view,name='student-dashboard'),
path('student-exam', views.student_exam_view,name='student-exam'),
path('take-exam/<int:pk>', views.take_exam_view,name='take-exam'),
path('start-exam/<int:pk>', views.start_exam_view,name='start-exam'),

path('calculate-marks', views.calculate_marks_view,name='calculate-marks'),
path('view-result', views.view_result_view,name='view-result'),
path('check-marks/<int:pk>', views.check_marks_view,name='check-marks'),
path('student-marks', views.student_marks_view,name='student-marks'),

]
    


