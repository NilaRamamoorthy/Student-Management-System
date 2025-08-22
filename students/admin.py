from django.contrib import admin

# Register your models here.

from .models import Student, Enrollment

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'get_status')
    search_fields = ('name',)
    inlines = [EnrollmentInline]

    def get_status(self, obj):
        latest_enrollment = obj.enrollments.last()
        return latest_enrollment.status if latest_enrollment else "No Enrollment"
    get_status.short_description = "Status"


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course_name', 'status')
    list_filter = ('status',)
