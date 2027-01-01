from django.db import models
class PageVisit(models.Model):
    session_key = models.CharField(max_length=40, db_index=True)
    page_name = models.CharField(max_length=80)
    previous_page = models.CharField(max_length=80, blank=True)
    visited_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.page_name} ({self.visited_at:%Y-%m-%d %H:%M})"
