from django.contrib import admin
from django.urls import path
from myapp.views import PersonaApiView


urlpatterns =[
    path('admin/',admin.site.urls),
    path("person/",PersonaApiView.as_view())
]