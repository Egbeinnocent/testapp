from django import forms
from . import models
from django.contrib.auth.models import User


class TeacherUserForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['first_name','last_name','username','password']
        widgets = {
        'password': forms.PasswordInput(render_value=True)
        }
    def __init__(self, *args, **kwargs):
        super(TeacherUserForm, self).__init__(*args, **kwargs)
        self.fields['password'].widget.attrs['value'] = 'Password'

class TeacherForm(forms.ModelForm):
    class Meta:
        model=models.Lecturer
        fields=['middle_name','address','mobile','staff_no','profile_pic','allocated_course']

class CourseForm(forms.ModelForm):
    class Meta:
        model=models.Course
        fields=['course_title','course_code','agregt']