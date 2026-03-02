# Cinemagic - Simple Cinema Dashboard

A beautifully designed simple cinema application built with Django. This system handles cinemas, movies, showtimes, promotions, categories, and banners.

## Features
- **Cinemas & Showtimes**: Easy association between cinemas, locations, and showtimes
- **Movies**: Management of movies including posters, duration, genres, release dates
- **Banners & Promotions**: Ability to post promotional blog entries and display featured banners on the dashboard
- **Glassmorphic Aesthetic UI**: A highly responsive frontend dashboard
- **Django Admin integration**: Includes a pre-configured admin account to manage records.

## Requirements
- Python 3.10+
- Django 5.0+
- Pillow (for handling media uploads)

## How to Install and Run Locally

1. **Fork and Clone the Repository**
   Fork this repository to your account, then clone it locally:
   ```bash
   git clone <your-fork-url>
   cd simple_cinema
   ```

2. **Set up Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install django pillow
   ```

4. **Apply Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Seed the Admin Account**
   Run the quick seed script to create the initial admin account:
   ```bash
   python seed_admin.py
   ```
   *Note: This creates an admin user with Username: `admin` and Password: `admin@123`*

6. **Run the Server on Port 8000**
   It's important that the application runs, just execute:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```
   Head to `http://127.0.0.1:8000` to see the dashboard. Head to `http://127.0.0.1:8000/admin` to manage your data!

7. **Run Tests**
   You run the simple testing suite via the command:
   ```bash
   python manage.py test
   ```

## Contribution
1. Fork it!
2. Create your feature branch (`git checkout -b feature/my-new-feature`)
3. Commit your changes (`git commit -am 'Add some feature'`)
4. Push to the branch (`git push origin feature/my-new-feature`)
5. Create a new Pull Request
