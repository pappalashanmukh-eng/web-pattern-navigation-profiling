from django.contrib import admin
from .models import PageVisit
@admin.register(PageVisit)
class PageVisitAdmin(admin.ModelAdmin):
    list_display = ("page_name", "session_key", "previous_page", "visited_at")
    list_filter = ("page_name", "visited_at")
    search_fields = ("session_key", "page_name")
