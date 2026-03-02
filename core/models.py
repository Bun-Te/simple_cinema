from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Banner(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='banners/')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='banners')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class Genre(models.Model):
    name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

class Movie(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    poster = models.ImageField(upload_to='movies/')
    trailer_url = models.URLField(blank=True, null=True)
    duration_minutes = models.PositiveIntegerField()
    release_date = models.DateField()
    genres = models.ManyToManyField(Genre, related_name='movies')
    
    def __str__(self):
        return self.title

class PromotionBlog(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='promotions/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class Location(models.Model):
    city = models.CharField(max_length=100)
    address = models.TextField()
    
    def __str__(self):
        return f"{self.city} - {self.address}"

class Cinema(models.Model):
    name = models.CharField(max_length=100)
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='cinemas')
    
    def __str__(self):
        return self.name

class TimeShow(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='shows')
    cinema = models.ForeignKey(Cinema, on_delete=models.CASCADE, related_name='shows')
    start_time = models.DateTimeField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    
    def __str__(self):
        return f"{self.movie.title} at {self.cinema.name} - {self.start_time.strftime('%Y-%m-%d %H:%M')}"
