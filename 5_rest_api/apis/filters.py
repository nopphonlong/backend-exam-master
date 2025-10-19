import django_filters
from .models import School, Classroom, Teacher, Student

# code here
class SchoolFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = School
        fields = ['schoolname']


class ClassroomFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name='school__id')

    class Meta:
        model = Classroom
        fields = ['school']

class TeacherFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(method='filter_by_school')
    classroom = django_filters.NumberFilter(field_name='classrooms__id')
    firstname = django_filters.CharFilter(lookup_expr='icontains')
    lastname = django_filters.CharFilter(lookup_expr='icontains')
    gender = django_filters.CharFilter()

    class Meta:
        model = Teacher
        fields = ['school', 'classroom', 'firstname', 'lastname', 'gender']

    def filter_by_school(self, queryset, name, value):
        return queryset.filter(classrooms__school__id=value).distinct()

class StudentFilter(django_filters.FilterSet):
    school = django_filters.NumberFilter(field_name='classroom__school__id')
    classroom = django_filters.NumberFilter(field_name='classroom__id')
    firstname = django_filters.CharFilter(lookup_expr='icontains')
    lastname = django_filters.CharFilter(lookup_expr='icontains')
    gender = django_filters.CharFilter()

    class Meta:
        model = Student
        fields = ['school', 'classroom', 'firstname', 'lastname', 'gender']
