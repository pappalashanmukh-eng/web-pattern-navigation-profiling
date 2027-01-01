from collections import Counter
from django.db.models import Count
from django.shortcuts import render
from .models import PageVisit

def page(request, page_name):
    if not request.session.session_key:
        request.session.create()
    previous = request.session.get("previous_page", "")
    PageVisit.objects.create(
        session_key=request.session.session_key,
        page_name=page_name,
        previous_page=previous,
    )
    request.session["previous_page"] = page_name
    return render(request, "page.html", {"page_name": page_name})

def dashboard(request):
    visits = PageVisit.objects.all()
    popular_pages = visits.values("page_name").annotate(total=Count("id")).order_by("-total")
    transitions = Counter(
        (v.previous_page, v.page_name) for v in visits if v.previous_page
    )
    top_transitions = [
        {"from_page": pair[0], "to_page": pair[1], "total": total}
        for pair, total in transitions.most_common(10)
    ]
    context = {
        "total_visits": visits.count(),
        "unique_visitors": visits.values("session_key").distinct().count(),
        "popular_pages": popular_pages,
        "top_transitions": top_transitions,
    }
    return render(request, "dashboard.html", context)
