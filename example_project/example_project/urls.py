from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('expenses/', include('expense_tracker.urls')),
    path('admin/', admin.site.urls),
]
