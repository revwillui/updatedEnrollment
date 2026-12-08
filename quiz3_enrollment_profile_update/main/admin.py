from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_number", "first_name", "last_name", "course", "year_level", "enrollment_status")
    search_fields = ("student_number", "first_name", "last_name", "email")
    list_filter = ("course", "year_level", "enrollment_status")
