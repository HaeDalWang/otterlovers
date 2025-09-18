from django.contrib import admin
from .models import Aquarium, Review, ReviewHelpful, ReviewImage

@admin.register(Aquarium)
class AquariumAdmin(admin.ModelAdmin):
    list_display = ['name', 'location', 'has_otters', 'review_count', 'average_rating']
    list_filter = ['has_otters', 'location', 'created_at']
    search_fields = ['name', 'location', 'otter_species']
    readonly_fields = ['average_rating', 'review_count', 'created_at', 'updated_at']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'aquarium', 'rating', 'otter_experience_rating', 
                   'recommended', 'visit_date', 'helpful_count']
    list_filter = ['rating', 'otter_experience_rating', 'recommended', 'crowd_level', 'visit_date']
    search_fields = ['title', 'content', 'author__username', 'aquarium__name']
    readonly_fields = ['helpful_count', 'created_at', 'updated_at']

@admin.register(ReviewImage)
class ReviewImageAdmin(admin.ModelAdmin):
    list_display = ['review', 'caption', 'created_at']
    list_filter = ['created_at']

@admin.register(ReviewHelpful)
class ReviewHelpfulAdmin(admin.ModelAdmin):
    list_display = ['user', 'review', 'created_at']
    list_filter = ['created_at']