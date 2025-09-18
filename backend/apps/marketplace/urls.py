from django.urls import path
from . import views

urlpatterns = [
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('products/', views.ProductListCreateView.as_view(), name='product-list'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('products/<int:product_id>/favorite/', views.toggle_favorite, name='product-favorite'),
    path('products/<int:product_id>/messages/', views.ProductMessagesView.as_view(), name='product-messages'),
    path('my-products/', views.UserProductsView.as_view(), name='user-products'),
    path('my-favorites/', views.UserFavoritesView.as_view(), name='user-favorites'),
    path('transactions/', views.TransactionListCreateView.as_view(), name='transaction-list'),
    path('transactions/<int:pk>/', views.TransactionDetailView.as_view(), name='transaction-detail'),
]