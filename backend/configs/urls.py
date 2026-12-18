from django.conf import settings
from django.urls import path
from django.views.generic import TemplateView
from django.views.static import serve

from .views import homepage


def public_file(request, resource):
    if resource == "index.html":
        return homepage(request)
    if resource.startswith(("assets/", "images/")):
        directory, _, filename = resource.partition("/")
        root = settings.ROOT / directory
        if (root / filename).is_file():
            return serve(request, filename, document_root=root)
    if resource.endswith("/"):
        resource += "index.html"
    return serve(request, resource, document_root=settings.ARCHIVE)


urlpatterns = [
    path("", homepage),
    path("projects/noa/", TemplateView.as_view(template_name="noa.html"), name="noa"),
    path("projects/noa/index.html", TemplateView.as_view(template_name="noa.html")),
    path("<path:resource>", public_file),
]
