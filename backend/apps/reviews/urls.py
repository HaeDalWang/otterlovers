from django.urls import path
from . import views

urlpatterns = [
    path('aquariums/', views.AquariumListCreateView.as_view(), name='aquarium-list'),
    path('aquariums/<int:pk>/', views.AquariumDetailView.as_view(), name='aquarium-detail'),
    path('aquariums/<int:aquarium_id>/reviews/', views.AquariumReviewsView.as_view(), name='aquarium-reviews'),
    path('reviews/<int:pk>/', views.ReviewDetailView.as_view(), name='review-detail'),
    path('reviews/<int:review_id>/helpful/', views.toggle_helpful, name='review-helpful'),
    path('my-reviews/', views.UserReviewsView.as_view(), name='user-reviews'),
]