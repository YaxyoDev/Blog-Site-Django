from django.contrib import admin
from .models import (
    User, Post, Comment, Like, Follow, SearchHistory
)

# Register your models here.

@admin.register(User)
class adminUser(admin.ModelAdmin):
    list_display = ('full_name', 'username', 'is_staff', 'is_superuser', 'created_at')
    search_fields = ('full_name', 'username',)
    list_per_page = 10
    
admin.site.register(Post)

admin.site.register(Comment)

admin.site.register(Like)

admin.site.register(Follow)

admin.site.register(SearchHistory)
