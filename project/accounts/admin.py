from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

# Register your models here.

class CustomUserAdmin(UserAdmin):

    model = CustomUser
    list_display = ['username','email','phone_number','is_staff','role']
    add_fieldsets = UserAdmin.add_fieldsets + ((None,{'classes':('wide',),'fields':('role','email'),}),)
    fieldsets = UserAdmin.fieldsets + ((None,{'fields':('phone_number','profile_pic','role',)}),)

admin.site.register(CustomUser,CustomUserAdmin)