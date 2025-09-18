from django.contrib import admin
from .models import ConservationProject, ConservationNews, Volunteer

@admin.register(ConservationProject)
class ConservationProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'status', 'priority', 'location', 'start_date', 'created_by']
    list_filter = ['status', 'priority', 'location', 'start_date']
    search_fields = ['title', 'organization', 'location']
    readonly_fields = ['current_funding', 'funding_percentage', 'created_at', 'updated_at']

@admin.register(ConservationNews)
class ConservationNewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'source', 'published_date', 'created_by']
    list_filter = ['published_date', 'source']
    search_fields = ['title', 'content', 'source']

@admin.register(Volunteer)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ['user', 'project', 'joined_at']
    list_filter = ['joined_at', 'project__status']
    search_fields = ['user__username', 'project__title']