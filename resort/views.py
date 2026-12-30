from datetime import timedelta
from urllib.parse import urlencode

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST

from . import content
from .forms import EnquiryForm
from .models import Enquiry

staff_only = user_passes_test(lambda user: user.is_active and user.is_staff, login_url="login")


def home(request):
    form = EnquiryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        if not form.cleaned_data["website"]:
            form.save()
        messages.success(request, "Enquiry sent. We will get back to you about your dates.")
        return redirect(reverse("home") + "#enquire")

    return render(request, "resort/home.html", {
        "resort": settings.RESORT,
        "form": form,
        "offers": content.OFFERS,
        "seafood": content.SEAFOOD,
        # Stock photo, CC0: commons.wikimedia.org/wiki/File:Seafood_in_Jimbaran.jpg
        "seafood_photo": content.photo("seafood", ""),
        "gallery": content.GALLERY,
        "nearby": content.NEARBY,
        "route": content.ROUTE,
        "building": content.BUILDING,
        "deck": content.photo("deck", "Wooden balcony with long shadows and hills beyond the railing"),
        "balcony": content.photo("balcony", "Wooden armchairs on a balcony facing the hills"),
        "bed": content.photo("bed-window", "Double bed beside a large window looking out to the hills"),
        "elephants": content.photo("elephants", "Wild elephants walking past the forest above the Anayirangal reservoir"),
        "corner": content.photo("corner-room", "Double bed under a wooden ceiling, with a balcony door open to the hills"),
    })


@never_cache
@staff_only
def dashboard(request):
    show = request.GET.get("show")
    if show not in ("answered", "all"):
        show = "new"
    search = request.GET.get("q", "").strip()
    today = timezone.localdate()

    everything = Enquiry.objects.all()
    counts = {"new": everything.filter(answered=False).count(), "all": everything.count()}
    counts["answered"] = counts["all"] - counts["new"]

    found = everything
    if show != "all":
        found = found.filter(answered=show == "answered")
    if search:
        found = found.filter(Q(name__icontains=search) | Q(phone__icontains=search))

    return render(request, "resort/dashboard.html", {
        "page": Paginator(found, 25).get_page(request.GET.get("page")),
        "tabs": [("new", "New", counts["new"]), ("answered", "Answered", counts["answered"]),
                 ("all", "All", counts["all"])],
        "show": show,
        "search": search,
        "total": counts["all"],
        "arriving": everything.filter(check_in__range=(today, today + timedelta(days=7))).count(),
    })


@require_POST
@staff_only
def set_answered(request, pk):
    enquiry = get_object_or_404(Enquiry, pk=pk)
    enquiry.answered = request.POST.get("answered") == "1"
    enquiry.save(update_fields=["answered"])
    state = "answered" if enquiry.answered else "new"
    messages.success(request, f"{enquiry.name} marked as {state}.")
    back = {k: request.POST[k] for k in ("show", "q", "page") if request.POST.get(k)}
    return redirect(f"{reverse('dashboard')}?{urlencode(back)}")
