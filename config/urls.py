from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Sandalwood Resorts"
admin.site.site_title = "Sandalwood Resorts"
admin.site.index_title = "Guest enquiries"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("resort.urls")),
]
