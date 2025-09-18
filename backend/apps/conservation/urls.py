from django.urls import path
from . import views

urlpatterns = [
    path('projects/', views.ConservationProjectListCreateView.as_view(), name='conservation-projects'),
    path('projects/<int:pk>/', views.ConservationProjectDetailView.as_view(), name='conservation-project-detail'),
    path('projects/<int:project_id>/volunteer/', views.volunteer_for_project, name='volunteer-for-project'),
    path('projects/<int:project_id>/volunteer/cancel/', views.cancel_volunteer, name='cancel-volunteer'),
    path('projects/<int:project_id>/volunteers/', views.ProjectVolunteersView.as_view(), name='project-volunteers'),
    path('news/', views.ConservationNewsListCreateView.as_view(), name='conservation-news'),
    path('news/<int:pk>/', views.ConservationNewsDetailView.as_view(), name='conservation-news-detail'),
]