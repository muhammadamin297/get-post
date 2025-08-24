from django.contrib import admin
from django.urls import path
from configapp.views import StudentAPI

urlpatterns = [
    path('admin/', admin.site.urls),
    path("students/", StudentAPI.as_view()),  # GET va POST shu yerda
]
