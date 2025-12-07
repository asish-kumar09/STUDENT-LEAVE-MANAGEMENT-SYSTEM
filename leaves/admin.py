from django.contrib import admin
from .models import Profile, LeaveRequest

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')

@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ('student', 'from_date', 'to_date', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('student__username', 'reason')


# Register your models here.
