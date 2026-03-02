from rest_framework import serializers
from .models import Banner, Movie, PromotionBlog, Cinema, TimeShow, Category, Genre, Location

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'

class LocationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Location
        fields = '__all__'

class BannerSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    class Meta:
        model = Banner
        fields = '__all__'

class MovieSerializer(serializers.ModelSerializer):
    genres = GenreSerializer(many=True, read_only=True)
    class Meta:
        model = Movie
        fields = '__all__'

class CinemaSerializer(serializers.ModelSerializer):
    location = LocationSerializer(read_only=True)
    class Meta:
        model = Cinema
        fields = '__all__'

class TimeShowSerializer(serializers.ModelSerializer):
    movie = MovieSerializer(read_only=True)
    cinema = CinemaSerializer(read_only=True)
    class Meta:
        model = TimeShow
        fields = '__all__'

class PromotionBlogSerializer(serializers.ModelSerializer):
    class Meta:
        model = PromotionBlog
        fields = '__all__'
