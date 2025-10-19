from rest_framework import serializers
from .models import School, Classroom, Teacher, Student

# code here
class SchoolSerializer(serializers.ModelSerializer):

    class Meta:
        model = School
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class ClassroomSerializer(serializers.ModelSerializer):
    teachers = TeacherSerializer(many=True, read_only=True)
    students = StudentSerializer(many=True, read_only=True)
    school = SchoolSerializer(read_only=True)

    class Meta:
        model = Classroom
        fields = ['id','grade','room','school','students','teachers']

class TeacherDetailSerializer(serializers.ModelSerializer):
    classrooms = ClassroomSerializer(many=True, read_only=True)

    class Meta:
        model = Teacher
        fields = ['id','firstname','lastname','gender','classrooms']


class CreateClassroomSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Classroom
        fields = '__all__'



class SchoolDetailSerializer(serializers.ModelSerializer):
    classrooms_count = serializers.IntegerField(source='classrooms.count', read_only=True)
    teachers_count = serializers.SerializerMethodField()
    students_count = serializers.SerializerMethodField()

    class Meta:
        model = School
        fields = ['id', 'schoolname', 'shortname', 'address',
                  'classrooms_count', 'teachers_count', 'students_count']

    def get_teachers_count(self, obj):
        return sum(c.teachers.count() for c in obj.classrooms.all())

    def get_students_count(self, obj):
        return sum(c.students.count() for c in obj.classrooms.all())


class StudentDetailSerializer(serializers.ModelSerializer):
    classrooms = ClassroomSerializer(many=True, read_only=True)

    class Meta:
        model = Student
        fields = ['id','firstname','lastname','gender','classrooms']
