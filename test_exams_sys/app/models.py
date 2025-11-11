from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password

# Create your models here.
class Student(models.Model):
    first_name = models.CharField(max_length=225, null=False)
    middle_name = models.CharField(max_length=225, null=False)
    last_name = models.CharField(max_length=225, null=False)
    RegNo = models.CharField(max_length=20, unique=True, null=False)
    profile_pic= models.ImageField(upload_to='profile_pic/Student/',null=True,blank=True)
    address = models.CharField(max_length=40)
    mobile = models.CharField(max_length=20,null=False)
    password = models.CharField(max_length=225, null=False)
    datetime = models.DateTimeField(default=timezone.now)

    @property
    def get_name(self):
        return self.first_name+" "+self.last_name
    @property
    def get_instance(self):
        return self
    def __str__(self):
        return self.first_name


class Course(models.Model):
   course_title = models.CharField(max_length=50)
   course_code = models.CharField(max_length=50)
   agregt = models.PositiveIntegerField()
   def __str__(self):
        return self.course_code

class Lecturer(models.Model):
    first_name = models.CharField(max_length=225, null=False)
    middle_name = models.CharField(max_length=225, null=False)
    last_name = models.CharField(max_length=225, null=False)
    email = models.CharField(max_length=225, null=False, default='')
    staff_no = models.CharField(max_length=225, null=False)
    profile_pic= models.ImageField(upload_to='profile_pic/Teacher/',null=True,blank=True)
    address = models.CharField(max_length=40)
    mobile = models.CharField(max_length=20,null=False)
    status= models.BooleanField(default=True)
    allocated_course = models.ForeignKey(Course, on_delete=models.CASCADE)
    password = models.CharField(max_length=225, null=False)
    last_login = models.DateTimeField(null=True, blank=True)

    @property
    def get_name(self):
        return self.first_name+" "+self.last_name
    @property
    def get_instance(self):
        return self
    def __str__(self):
        return self.first_name

class Question(models.Model):
    courseid=models.ForeignKey(Course,on_delete=models.CASCADE)
    
    lecturerid=models.ForeignKey(Lecturer,on_delete=models.CASCADE)
    marks=models.PositiveIntegerField()
    question=models.CharField(max_length=600)
    option1=models.CharField(max_length=200)
    option2=models.CharField(max_length=200)
    option3=models.CharField(max_length=200)
    option4=models.CharField(max_length=200)
    cat=(('Option1','Option1'),('Option2','Option2'),('Option3','Option3'),('Option4','Option4'))
    answer=models.CharField(max_length=200,choices=cat)
   

class Result(models.Model):
    student = models.ForeignKey(Student,on_delete=models.CASCADE)
    courseId = models.ForeignKey(Course,on_delete=models.CASCADE)
    marks = models.PositiveIntegerField()
    date = models.DateTimeField(default=timezone.now())
