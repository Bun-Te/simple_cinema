from django.contrib import admin
from .models import Category, Banner, Genre, Movie, PromotionBlog, Location, Cinema, TimeShow

# Premium Branding
admin.site.site_header = "🎬 Cinemagic Control Center"
admin.site.site_title = "Cinemagic Admin"
admin.site.index_title = "Welcome to the Magic Management Portal"

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_active', 'created_at')
    list_filter = ('is_active', 'category')
    search_fields = ('title',)

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'duration_minutes', 'release_date')
    search_fields = ('title',)
    list_filter = ('genres',)

@admin.register(PromotionBlog)
class PromotionBlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title',)

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('city', 'address')

@admin.register(Cinema)
class CinemaAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    list_filter = ('location',)

@admin.register(TimeShow)
class TimeShowAdmin(admin.ModelAdmin):
    list_display = ('movie', 'cinema', 'start_time', 'price')
    list_filter = ('cinema', 'movie', 'start_time')
