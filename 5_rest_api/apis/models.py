from django.db import models

# Create your models here.

class School(models.Model):
    schoolname = models.CharField(max_length=255)
    shortname = models.CharField(max_length=10)
    address = models.TextField()

    def __str__(self):
        return self.name
    
class Classroom(models.Model):
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name='classrooms')
    grade = models.CharField(max_length=10)
    room = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Student(models.Model):

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    classrooms = models.ManyToManyField(Classroom,related_name='students')
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    def __str__(self):
        return self.name
    
class Teacher(models.Model):

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    classrooms = models.ManyToManyField(Classroom, related_name='teachers')
    firstname = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    def __str__(self):
        return self.name
        