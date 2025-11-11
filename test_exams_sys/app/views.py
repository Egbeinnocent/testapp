from django.shortcuts import render, redirect
from django.db.models import Sum
from django.contrib.auth.models import Group
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required,user_passes_test
from django.conf import settings
from datetime import date, timedelta
from django.db.models import Q
from django.core.mail import send_mail
from .models import Student as SMODEL
from .models import Lecturer as TMODEL
from .models import Question,Course, Result
from . import forms
from django.contrib import messages
from django.contrib.auth.hashers import make_password,check_password
from django.contrib.auth import login
from django.urls import reverse

# Create your views here.

def index(request):
    return render(request,'exam/index.html')

def admin_dashboard_view(request):
    dict={
    'total_student':SMODEL.objects.all().count(),
    'total_teacher':TMODEL.objects.all().filter(status=True).count(),
    'total_course':Course.objects.all().count(),
    'total_question':Question.objects.all().count(),
    }
    return render(request,'exam/admin_dashboard.html',context=dict)
    
def admin_teacher_view(request):
    dict={
    'total_teacher':TMODEL.objects.all().filter(status=True).count(),
    # 'pending_teacher':TMODEL.objects.all().filter(status=False).count(),
    # 'salary':TMODEL.objects.all().filter(status=True).aggregate(Sum('salary'))['salary__sum'],
    }
    return render(request,'exam/admin_teacher.html',context=dict)

def admin_view_teacher_view(request):
    # teachers= TMODEL.objects.all().filter(status=True)
    teachers = TMODEL.objects.all()
    return render(request,'exam/admin_view_teacher.html',{'teachers':teachers})

def admin_student_view(request):
    dict={
    'total_student': SMODEL.objects.all().count(),
    }
    return render(request,'exam/admin_student.html',context=dict)

def admin_view_student_view(request):
    students= SMODEL.objects.all()
    return render(request,'exam/admin_view_student.html',{'students':students})


def admin_course_view(request):
    return render(request,'exam/admin_course.html')



def admin_question_view(request):
    return render(request,'exam/admin_question.html')

def admin_view_question_view(request):
    courses= Course.objects.all()
    return render(request,'exam/admin_view_question.html',{'courses':courses})


def admin_view_course_view(request):
    courses = Course.objects.all()
    return render(request,'exam/admin_view_course.html',{'courses':courses})

def admin_add_course_view(request):
    courseForm=forms.CourseForm()
    if request.method=='POST':
        courseForm=forms.CourseForm(request.POST)
        if courseForm.is_valid():        
            courseForm.save()
        else:
            print("form is invalid")
        return HttpResponseRedirect('/admin-view-course')
    return render(request,'exam/admin_add_course.html',{'courseForm':courseForm})

def delete_course_view(request,pk):
    course= Course.objects.get(id=pk)
    course.delete()
    return HttpResponseRedirect('/admin-view-course')

def teacher_signup_view(request):
    course = Course.objects.all()
    if request.method=='POST':
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        staff_no = request.POST.get('staff_no')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        allocated_course = request.POST.get('course')
        email = request.POST.get('email')
        profile_pic = request.FILES.get('profile_pic')
        password = request.POST.get('password')

        if not first_name or not last_name or not staff_no or not mobile or not address or not allocated_course or not email or not profile_pic:
            messages.error(request,'all fields are required')
            return render(request, 'exam/teachersignup.html')

        # Check if staff_no already exists
        elif TMODEL.objects.filter(staff_no=staff_no).exists():
            messages.error(request, 'staff number already exists')
            return render(request, 'exam/teachersignup.html')

        # Check if email already exists
        elif TMODEL.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'exam/teachersignup.html')
        else:
            courseid = Course.objects.get(id=allocated_course)
            hashpassword = make_password(password)
            teacher = TMODEL.objects.create(
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                staff_no=staff_no,
                mobile=mobile,
                address=address,
                allocated_course=courseid,
                email=email,
                profile_pic=profile_pic,
                password = hashpassword,
                status=True
            )
            teacher.save()
            if teacher:
                # subject = 'Account Created'
                # message = f'Dear {first_name} {last_name},\n\nYour account has been created successfully. Please wait for admin approval.\n\nRegards,\nTest Exams System'
                # email_from = settings.EMAIL_HOST_USER
                # recipient_list = [email]
                # send_mail(subject, message, email_from, recipient_list)
                pass
            else:
                messages.error(request, 'Failed to create teacher account.')
                return render(request, 'exam/teachersignup.html', context)
        
        return HttpResponseRedirect('admin-teacher')
    
    context={
        'course':course

    }
        
    return render(request,'exam/teachersignup.html', context)

def update_teacher_view(request,pk):

    teacher = TMODEL.objects.select_related('allocated_course').get(id=pk)
    courses = Course.objects.all()

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        staff_no = request.POST.get('staff_no')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        allocated_course_id = request.POST.get('course')
        email = request.POST.get('email')
        profile_pic = request.FILES.get('profile_pic')

        # Validate required fields
        if not first_name or not last_name or not staff_no or not mobile or not address or not allocated_course_id or not email:
            messages.error(request, 'All fields except profile picture are required.')
        else:
            # Check for staff_no and email uniqueness (excluding current teacher)
            if TMODEL.objects.exclude(id=pk).filter(staff_no=staff_no).exists():
                messages.error(request, 'Staff number already exists.')
            elif TMODEL.objects.exclude(id=pk).filter(email=email).exists():
                messages.error(request, 'Email already exists.')
            else:
                teacher.first_name = first_name
                teacher.middle_name = middle_name
                teacher.last_name = last_name
                teacher.staff_no = staff_no
                teacher.mobile = mobile
                teacher.address = address
                teacher.email = email
                teacher.allocated_course = Course.objects.get(id=allocated_course_id)
                if profile_pic:
                    teacher.profile_pic = profile_pic
                teacher.save()
                messages.success(request, 'Lecturer updated successfully.')
                return HttpResponseRedirect('/admin-view-teacher')

    context = {
        'teacher': teacher,
        'courses': courses,
    }
    return render(request,'exam/update_teacher.html', context)

def delete_teacher_view(request,pk):
    teacher=TMODEL.objects.get(id=pk)
    teacher.delete()
    return HttpResponseRedirect('/admin-view-teacher')

def admin_add_student(request):
    if request.method=='POST':
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        RegNo = request.POST.get('RegNo')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        password = request.POST.get('password')
        profile_pic = request.FILES.get('profile_pic')

        if not first_name or not last_name or not RegNo or not mobile or not address or not profile_pic or not password:
            messages.error(request,'all fields are required')
            return render(request, 'exam/admin_add_student.html')

        # Check if RegNo already exists
        elif SMODEL.objects.filter(RegNo=RegNo).exists():
            messages.error(request, 'Register number already exists')
            return render(request, 'exam/admin_add_student.html')

        else:
            hashpwd = make_password(password)
            student = SMODEL.objects.create(
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                RegNo=RegNo,
                mobile=mobile,
                address=address,
                password =hashpwd,
                profile_pic=profile_pic,
            )
            student.save()
            return HttpResponseRedirect('/admin-view-student')

    context={

    }
    return render(request,'exam/admin_add_student.html', context)

def update_student_view(request,pk):
    student = SMODEL.objects.get(id=pk)

    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        middle_name = request.POST.get('middle_name')
        last_name = request.POST.get('last_name')
        RegNo = request.POST.get('RegNo')
        mobile = request.POST.get('mobile')
        address = request.POST.get('address')
        profile_pic = request.FILES.get('profile_pic')

            # Validate required fields
        if not first_name or not last_name or not RegNo or not mobile or not address:
            messages.error(request, 'All fields except profile picture are required.')
        else:
            # Check for RegNo uniqueness (excluding current student)
            if SMODEL.objects.exclude(id=pk).filter(RegNo=RegNo).exists():
                messages.error(request, 'Register Number already exists.')
            else:
                student.first_name = first_name
                student.middle_name = middle_name
                student.last_name = last_name
                student.RegNo = RegNo
                student.mobile = mobile
                student.address = address
                if profile_pic:
                    student.profile_pic = profile_pic
                student.save()
                messages.success(request, 'Student updated successfully.')
                return HttpResponseRedirect('/admin-view-student')

    context = {
        'student': student,
    }
    return render(request,'exam/admin_update_student.html', context)

def delete_student_view(request,pk):
    student=SMODEL.objects.get(id=pk)
    student.delete()
    return HttpResponseRedirect('/admin-view-student')

# admin views ends here!
# teacher views starts here!

def teacher_dashboard_view(request):
    lecturersession = request.session.get('lecturer')
    if lecturersession is None:
        return HttpResponseRedirect('teacherlogin')
    else:
        dict={
        
        # 'total_course':QMODEL.Course.objects.all().count(),
        # 'total_question':QMODEL.Question.objects.all().count(),
        # 'total_student':SMODEL.Student.objects.all().count()
        }
    return render(request,'teacher/teacher_dashboard.html',context=dict)

def teacher_login_view(request):
    if request.method == 'POST':
        staff_number = request.POST.get('staff_number')
        password = request.POST.get('password')
        if not staff_number or not password:
            messages.error(request, 'enter details to login ')
            return HttpResponseRedirect('teacherlogin')
        else:
            try:
                teacher = TMODEL.objects.get(staff_no=staff_number)
                if check_password(password, teacher.password):
                    login(request, teacher)
                    request.session['lecturer'] = teacher.id
                    messages.success(request, 'login sucessfully')
                    return HttpResponseRedirect('teacher-dashboard')
                else:
                    messages.error(request, 'incorrect password')
                    return HttpResponseRedirect('teacherlogin')
            except TMODEL.DoesNotExist:
                 messages.error(request, 'invalid details')
                 return HttpResponseRedirect('teacherlogin')
            except Exception as e:
                messages.error(request, f'an error:{e}')
                return HttpResponseRedirect('teacherlogin')
    return render(request, 'teacher/teacherlogin.html')

def teacher_add_exam_view(request):
    lecturersession = request.session.get('lecturer')
    if lecturersession is None:
        return HttpResponseRedirect('teacherlogin')
    else:
        teacher = TMODEL.objects.select_related('allocated_course').get(id=lecturersession)

    return render(request,'teacher/teacher_add_exam.html',{'t':teacher})

def teacher_view_exam_view(request):
    lecturersession = request.session.get('lecturer')
    if lecturersession is None:
        return HttpResponseRedirect('teacherlogin')
    else:
        question = Question.objects.filter(lecturerid = lecturersession)
    context={
        'q': question
    }
    return render(request,'teacher/teacher_view_exam.html', context)

def teacher_exam_view(request):

    return render(request,'teacher/teacher_exam.html')

def teacher_add_question_view(request):
    lecturersession = request.session.get('lecturer')
    if lecturersession is None:
        return HttpResponseRedirect('teacherlogin')
    else:
        teacher = TMODEL.objects.select_related('allocated_course').get(id=lecturersession)
    
    if request.method == "POST":
        question = request.POST.get('question')
        marks = request.POST.get('marks')
        option1 = request.POST.get('option1')
        option2 = request.POST.get('option2')
        option3 = request.POST.get('option3')
        option4 = request.POST.get('option4')
        answer = request.POST.get('answer')

        if not  question or not marks or not option1 or not option2 or not option3 or not option4:
            messages.error(request, 'all field required')
            return HttpResponseRedirect('teacher-add-exam')
        else:
            try:
                teacherid = TMODEL.objects.select_related('allocated_course').get(id=lecturersession)
                data = Question.objects.create(
                    courseid= teacherid.allocated_course,
                    lecturerid=teacherid,
                    question=question,
                    marks=marks,
                    option1=option1,
                    option2=option2,
                    option3=option3,
                    option4=option4,
                    answer=answer
                )

                data.save()
                if data:
                    messages.success(request, 'question summited sucessfully')
                    return redirect('teacher-add-question')
                else:
                    messages.success(request, 'failed to add question')
                    return redirect('teacher-add-question')

            except Exception as e :
                messages.success(request, f'failed to add question due to: {e}')
                return redirect('teacher-add-question')
    context ={
        't':teacher
    }

    return render(request,'teacher/teacher_add_question.html', context)

def remove_question_view(request,pk):
    question=Question.objects.get(id=pk)
    question.delete()
    return HttpResponseRedirect('/teacher/teacher-view-question')

    # teacher views ends here!


#student views start here!!!!!!!!!!!!!!!!!!

def studentlogin(request):
    if request.method =='POST':
        regno = request.POST.get('regno')
        password = request.POST.get('password')

        if not regno or not password:
            messages.error(request, 'enter Registration Number and Password')
            return HttpResponseRedirect('studentlogin')
        else:
            try:
                student= SMODEL.objects.get(RegNo=regno)
                if check_password(password, student.password):
                    request.session['student'] = student.id
                    messages.success(request, 'login sucessfully')
                    return HttpResponseRedirect('student-dashboard')
                else:
                    messages.error(request, 'incorrect password')
                    return HttpResponseRedirect('studentlogin')
            except SMODEL.DoesNotExist:
                 messages.error(request, 'invalid details')
                 return HttpResponseRedirect('studentlogin')
            except Exception as e:
                messages.error(request, f'an error:{e}')
                return HttpResponseRedirect('studentlogin')
            
    return render(request, 'student/studentlogin.html')


def student_dashboard_view(request):
    studentsession = request.session.get('student')
    if not studentsession:
        return HttpResponseRedirect('studentlogin')
    else:
        dict={
        
        'total_course':Course.objects.all().count(),
        'total_question':Question.objects.all().count(),
        }
    return render(request,'student/student_dashboard.html', context=dict)




def student_exam_view(request):
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')
    else:
        courses=Course.objects.all()
    return render(request,'student/student_exam.html',{'courses':courses})


def take_exam_view(request,pk):
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')
    
    course= Course.objects.get(id=pk)
    total_questions= Question.objects.filter(courseid=course.id).count()
    questions= Question.objects.all().filter(courseid = course.id)
    total_marks=0
    for q in questions:
        total_marks=total_marks + q.marks
    
    return render(request,'student/take_exam.html',{'course':course,'total_questions':total_questions,'total_marks':total_marks})


def start_exam_view(request,pk):
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')
    
    course=Course.objects.get(id=pk)
    questions=Question.objects.all().filter(courseid = course.id).order_by('?')
    if request.method=='POST':
        pass
    response= render(request,'student/start_exam.html',{'course':course,'questions':questions})
    response.set_cookie('course_id',course.id)
    return response

from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def calculate_marks_view(request):
    """
    Calculates and saves the total marks for a student's quiz submission.
    This function processes the form data submitted via a POST request
    using a reliable iteration and data retrieval pattern.
    """
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')

    # Process the form submission
    if request.method == 'POST':
        course_id = request.POST.get('course_id')

        if course_id:
            try:
                course = Course.objects.get(id=course_id)
                questions = Question.objects.filter(courseid=course.id)
                student = SMODEL.objects.get(id=studentsession)
            except Course or SMODEL.DoesNotExist:
                # Handle cases where the course or student does not exist
                return HttpResponseRedirect('view-error')

            final_score = 0
            # Iterate through each question to get its correct answer
            for question in questions:
                # Use request.POST.get with a unique key to get the submitted answer
                # The key format 'q-{question.id}' is a good practice from your example
                submitted_answer = request.POST.get(f'q-{question.id}', '')
                correct_answer = question.answer  # Assuming 'answer' is the field with the correct option text
                
                # --- TEMPORARY DEBUGGING PRINT STATEMENT ---
                print(f"Question ID: {question.id}")
                print(f"Submitted Answer: '{submitted_answer.strip().lower()}'")
                print(f"Correct Answer: '{correct_answer.strip().lower()}'")
                print("-" * 20)
                # -------------------------------------------

                score_earned = 0
                # Compare submitted answer with the correct answer from the database
                if submitted_answer.strip().lower() == correct_answer.strip().lower():
                    score_earned = question.marks

                final_score += score_earned

            # Create and save the result object with the final score
            result = Result()
            result.marks = final_score
            result.courseId = course
            result.student = student
            result.save()

            return HttpResponseRedirect('view-result')

    # If the request is not a POST, redirect to the beginning of the quiz or an error page
    return HttpResponseRedirect('start-quiz')




def view_result_view(request):
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')
    else:
        courses=Course.objects.all()
    return render(request,'student/view_result.html',{'courses':courses})
    


def check_marks_view(request,pk):
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')
    
    course= Course.objects.get(id=pk)
    student = SMODEL.objects.get(id = studentsession)
    results= Result.objects.all().filter(courseId=course).filter(student=student)
    return render(request,'student/check_marks.html',{'results':results})


def student_marks_view(request):
    studentsession = request.session.get('student')
    if studentsession is None:
        return HttpResponseRedirect('student')
    
    courses=Course.objects.all()
    return render(request,'student/student_marks.html',{'courses':courses})

#student views end here!!!!!!!!!!!!!!!!!!!!!