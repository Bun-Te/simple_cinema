from django.test import TestCase
from django.urls import reverse
from .models import Category, Banner, Genre, Movie, PromotionBlog, Location, Cinema, TimeShow
from django.utils import timezone
from datetime import timedelta

class CoreModelTests(TestCase):
    def setUp(self):
        # Create models to test
        self.category = Category.objects.create(name="Featured")
        self.genre = Genre.objects.create(name="Action")
        
        self.movie = Movie.objects.create(
            title="Epic Adventure",
            description="A journey of a lifetime.",
            duration_minutes=120,
            release_date=timezone.now().date()
        )
        self.movie.genres.add(self.genre)
        
        self.location = Location.objects.create(
            city="New York",
            address="123 Cinema Street"
        )
        self.cinema = Cinema.objects.create(
            name="Cinemagic 4DX",
            location=self.location
        )
        
        self.show = TimeShow.objects.create(
            movie=self.movie,
            cinema=self.cinema,
            start_time=timezone.now() + timedelta(days=1),
            price=15.99
        )
        
        self.banner = Banner.objects.create(
            title="Summer Blockbusters",
            category=self.category,
            is_active=True
        )
        
        self.promo = PromotionBlog.objects.create(
            title="50% Off Popcorn",
            content="Get half price popcorn this weekend!"
        )

    def test_movie_creation(self):
        self.assertEqual(self.movie.title, "Epic Adventure")
        self.assertEqual(self.movie.genres.count(), 1)
        
    def test_cinema_creation(self):
        self.assertEqual(self.cinema.name, "Cinemagic 4DX")
        self.assertEqual(self.cinema.location.city, "New York")

    def test_show_creation(self):
        self.assertEqual(self.show.price, 15.99)
        self.assertEqual(self.show.movie, self.movie)


class DashboardViewTests(TestCase):
    def test_dashboard_status_code(self):
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        
    def test_dashboard_contains_elements(self):
        # Ensure that models we render pass through nicely
        Category.objects.create(name="Test Category")
        response = self.client.get(reverse('dashboard'))
        
        self.assertContains(response, "Cinemagic")
        self.assertContains(response, "Overview")
        self.assertTemplateUsed(response, "core/dashboard.html")
