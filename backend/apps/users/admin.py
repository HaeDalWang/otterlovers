from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth import get_user_model

User = get_user_model()

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'favorite_otter_species', 'location', 'created_at']
    list_filter = ['favorite_otter_species', 'location', 'created_at']
    search_fields = ['username', 'email', 'location']
    
    fieldsets = UserAdmin.fieldsets + (
        ('추가 정보', {'fields': ('bio', 'location', 'favorite_otter_species', 'profile_image')}),
    )