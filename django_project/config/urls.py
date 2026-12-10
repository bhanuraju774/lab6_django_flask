from django.contrib import admin
from django.urls import path
from greetings import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("greet/<str:name>/", views.greet, name="greet"),
    path("messages/", views.message_list, name="message_list"),
]
