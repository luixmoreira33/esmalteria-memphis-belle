from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'phone', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Memphis Belle', {'fields': ('role', 'phone', 'birth_date', 'avatar')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Memphis Belle', {'fields': ('role', 'phone')}),
    )
