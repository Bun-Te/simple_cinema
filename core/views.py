from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from rest_framework import viewsets
from .models import (Banner, Movie, PromotionBlog, Cinema, TimeShow, 
                     Category, Genre, Location)
from .serializers import (BannerSerializer, MovieSerializer, PromotionBlogSerializer, 
                           CinemaSerializer, TimeShowSerializer, CategorySerializer,
                           GenreSerializer)
from .forms import (MovieForm, BannerForm, GenreForm, CategoryForm, 
                    PromotionBlogForm, LocationForm, CinemaForm, TimeShowForm)

# --- API ViewSets (Full CRUD) ---

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class GenreViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

class BannerViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = BannerSerializer
    
    def get_queryset(self):
        queryset = Banner.objects.all().select_related('category').order_by('-created_at')
        category_id = self.request.query_params.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        return queryset

class MovieViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Movie.objects.all().prefetch_related('genres').order_by('-release_date')
    serializer_class = MovieSerializer

class PromotionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PromotionBlog.objects.all().order_by('-created_at')
    serializer_class = PromotionBlogSerializer

class CinemaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Cinema.objects.all().select_related('location')
    serializer_class = CinemaSerializer

class TimeShowViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TimeShow.objects.all().select_related('movie', 'cinema').order_by('start_time')
    serializer_class = TimeShowSerializer

# --- Dashboard Views ---

def dashboard(request):
    section = request.GET.get('section', 'overview')
    
    context = {
        'is_manage': True,
        'section': section,
        'banners': Banner.objects.all().select_related('category').order_by('-created_at'),
        'movies': Movie.objects.all().prefetch_related('genres').order_by('-release_date'),
        'promotions': PromotionBlog.objects.all().order_by('-created_at'),
        'cinemas': Cinema.objects.all().select_related('location'),
        'time_shows': TimeShow.objects.all().select_related('movie', 'cinema').order_by('start_time'),
        'genres': Genre.objects.all(),
        'categories': Category.objects.all(),
        'locations': Location.objects.all(),
    }
    return render(request, 'core/dashboard.html', context)

# --- Universal CRUD Views (Simmple pattern) ---

def entity_add(request, entity_type):
    forms_map = {
        'movie': (MovieForm, 'Add Movie'),
        'banner': (BannerForm, 'Add Banner'),
        'genre': (GenreForm, 'Add Genre'),
        'category': (CategoryForm, 'Add Category'),
        'promotion': (PromotionBlogForm, 'Add Promotion'),
        'location': (LocationForm, 'Add Location'),
        'cinema': (CinemaForm, 'Add Cinema'),
        'timeshow': (TimeShowForm, 'Add Showtime'),
    }
    
    form_class, title = forms_map.get(entity_type, (None, None))
    if not form_class:
        return redirect('dashboard')

    if request.method == 'POST':
        form = form_class(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save()
            messages.success(request, f"{entity_type.capitalize()} added successfully!")
            return redirect(f'/?manage=1&section={entity_type}s')
    else:
        form = form_class()
    
    return render(request, 'core/movie_form.html', {'form': form, 'title': title})

def entity_edit(request, entity_type, pk):
    models_map = {
        'movie': (Movie, MovieForm, 'Edit Movie'),
        'banner': (Banner, BannerForm, 'Edit Banner'),
        'genre': (Genre, GenreForm, 'Edit Genre'),
        'category': (Category, CategoryForm, 'Edit Category'),
        'promotion': (PromotionBlogForm, 'Edit Promotion'), # Correction: model name is PromotionBlog
        'location': (Location, LocationForm, 'Edit Location'),
        'cinema': (Cinema, CinemaForm, 'Edit Cinema'),
        'timeshow': (TimeShow, TimeShowForm, 'Edit Showtime'),
    }
    
    # Correction for PromotionBlog mapping
    if entity_type == 'promotion':
        model, form_class, title = PromotionBlog, PromotionBlogForm, 'Edit Promotion'
    else:
        model, form_class, title = models_map.get(entity_type, (None, None, None))

    if not model:
        return redirect('dashboard')

    instance = get_object_or_404(model, pk=pk)
    
    if request.method == 'POST':
        form = form_class(request.POST, request.FILES, instance=instance)
        if form.is_valid():
            form.save()
            messages.success(request, f"{entity_type.capitalize()} updated!")
            return redirect(f'/?section={entity_type}s')
    else:
        form = form_class(instance=instance)
    
    return render(request, 'core/movie_form.html', {'form': form, 'title': title})

def entity_delete(request, entity_type, pk):
    models_map = {
        'movie': Movie,
        'banner': Banner,
        'genre': Genre,
        'category': Category,
        'promotion': PromotionBlog,
        'location': Location,
        'cinema': Cinema,
        'timeshow': TimeShow,
    }
    
    model = models_map.get(entity_type)
    if model:
        instance = get_object_or_404(model, pk=pk)
        instance.delete()
        messages.success(request, f"{entity_type.capitalize()} deleted!")
    
    return redirect(f'/?manage=1&section={entity_type}s')

def api_docs(request):
    return render(request, 'core/api_docs.html')
