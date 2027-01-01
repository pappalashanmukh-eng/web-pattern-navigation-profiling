from django.contrib import admin
from django.urls import path
from tracker import views
urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.page, {"page_name": "Home"}, name="home"),
    path("about/", views.page, {"page_name": "About"}, name="about"),
    path("services/", views.page, {"page_name": "Services"}, name="services"),
    path("contact/", views.page, {"page_name": "Contact"}, name="contact"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
