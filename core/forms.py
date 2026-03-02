from django import forms
from .models import (Movie, Banner, Genre, Category, PromotionBlog, 
                     Location, Cinema, TimeShow)

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = '__all__'
        widgets = {
            'release_date': forms.DateInput(attrs={'type': 'date'}),
        }

class BannerForm(forms.ModelForm):
    class Meta:
        model = Banner
        fields = '__all__'

class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = '__all__'

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class PromotionBlogForm(forms.ModelForm):
    class Meta:
        model = PromotionBlog
        fields = '__all__'

class LocationForm(forms.ModelForm):
    class Meta:
        model = Location
        fields = '__all__'

class CinemaForm(forms.ModelForm):
    class Meta:
        model = Cinema
        fields = '__all__'

class TimeShowForm(forms.ModelForm):
    class Meta:
        model = TimeShow
        fields = '__all__'
        widgets = {
            'start_time': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
