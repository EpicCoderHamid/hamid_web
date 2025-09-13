from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),   # <-- fixed "urls"
    path('about', include('about')),   # <-- fixed "urls"
    path('contact', include('contact')),   # <-- fixed "urls"
    path('services', include('services')),   # <-- fixed "urls"
]
