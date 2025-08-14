from django.contrib import admin

# Register your models here.
from .models import Batch, Student, Faculty, Subject, SubjectAllotment, AttendanceRecord

@admin.register(Batch)
class BatchAdmin(admin.ModelAdmin):
    list_display = ('year', 'semester')
    search_fields = ('year',)

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'usn', 'batch')
    search_fields = ('name', 'usn')
    list_filter = ('batch',)

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('id', 'name')

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'batch')
    list_filter = ('batch',)

@admin.register(SubjectAllotment)
class SubjectAllotmentAdmin(admin.ModelAdmin):
    list_display = ('faculty', 'subject')

@admin.register(AttendanceRecord)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'date', 'status')
    list_filter = ('date', 'status', 'subject')
    search_fields = ('student__name', 'subject__name')

