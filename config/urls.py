from django.contrib import admin
from django.urls import path
from core import views
urlpatterns = [
 path("admin/", admin.site.urls), path("", views.home, name="home"),
 path("analyze/", views.analyze, name="analyze"),
 path("signup/", views.signup_view, name="signup"),
 path("login/", views.login_view, name="login"),
 path("logout/", views.logout_view, name="logout"),
 path("upload/", views.upload_view, name="upload"),
]
