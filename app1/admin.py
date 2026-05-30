from django.contrib import admin

from app1.models import employee

# Register your models here.

class employeeAdmin(admin.ModelAdmin):
    list_display = ['emp_id','emp_name','emp_salary']
    ordering = ['emp_id']
    
admin.site.register(employee,employeeAdmin)
