from django.contrib import admin
from django.urls import path, include   # 👈 include needed

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app1.urls')),  # 👈 CONNECT APP
]
