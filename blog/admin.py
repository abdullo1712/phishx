# admin.py
from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Industry, Blog
from django.contrib.auth.models import User, Group


admin.site.unregister(Group)
admin.site.unregister(User)


@admin.register(User)
class CustomUserAdmin(ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)


@admin.register(Blog)
class BlogAdmin(ModelAdmin):
    list_display = ('title', 'author', 'created_date')
    list_filter = ('author', 'created_date')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'created_date'
    ordering = ('-created_date',)

    class Media:
        js = ('https://cdn.ckeditor.com/4.20.1/standard/ckeditor.js',)


@admin.register(Industry)
class IndustryAdmin(ModelAdmin):
    list_display = ('id', 'title')
    search_fields = ('title',)
