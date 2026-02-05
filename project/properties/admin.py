from django.contrib import admin
from .models import Properties , PropertyImages

# Register your models here.

class PropertyImageInline(admin.TabularInline):

    model = PropertyImages
    extra = 5
    max_num = 5


@admin.register(Properties)
class PropertyAdmin(admin.ModelAdmin):


    inlines = [PropertyImageInline]