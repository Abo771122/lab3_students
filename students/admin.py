from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    # ترتيب الحقول كما تريد
    fields = ('first_name', 'last_name', 'age', 'gender', 'academic_year', 'status')
    
    list_display = ('first_name', 'last_name', 'age', 'gender', 'academic_year', 'status')
    list_filter = ('gender', 'status', 'academic_year')
    search_fields = ('first_name', 'last_name')