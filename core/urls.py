from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView
from . import views

router = DefaultRouter()
router.register(r'banners', views.BannerViewSet, basename='banner')
router.register(r'movies', views.MovieViewSet)
router.register(r'promotions', views.PromotionViewSet)
router.register(r'cinemas', views.CinemaViewSet)
router.register(r'timeshows', views.TimeShowViewSet)
router.register(r'categories', views.CategoryViewSet)
router.register(r'genres', views.GenreViewSet)

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    
    # Universal CRUD Paths
    path('manage/add/<str:entity_type>/', views.entity_add, name='entity-add'),
    path('manage/edit/<str:entity_type>/<int:pk>/', views.entity_edit, name='entity-edit'),
    path('manage/delete/<str:entity_type>/<int:pk>/', views.entity_delete, name='entity-delete'),
    
    # Legacy paths (redirect to universal if needed, or keep for compatibility)
    path('movie/add/', views.entity_add, {'entity_type': 'movie'}, name='movie-add'),
    path('movie/delete/<int:pk>/', views.entity_delete, {'entity_type': 'movie'}, name='movie-delete'),
    path('banner/delete/<int:pk>/', views.entity_delete, {'entity_type': 'banner'}, name='banner-delete'),
    
    # API and Docs
    path('api/v1/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', views.api_docs, name='api-docs'),
]
