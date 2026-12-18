from shutil import copytree

from django.conf import settings
from django.core.management.base import BaseCommand
from django.test import Client
from django.urls import reverse


class Command(BaseCommand):
    help = "Export the Django homepage and existing public URLs to _site."

    def handle(self, *args, **options):
        output = settings.ROOT / "_site"
        client = Client(HTTP_HOST="localhost")
        copytree(settings.ARCHIVE, output, dirs_exist_ok=True)
        for directory in ("assets", "images"):
            copytree(settings.ROOT / directory, output / directory, dirs_exist_ok=True)
        for url in ("/", reverse("noa")):
            response = client.get(url)
            if response.status_code != 200:
                raise RuntimeError(f"Cannot export {url} (HTTP {response.status_code})")
            directory = output / url.strip("/")
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "index.html").write_bytes(response.content)
        (output / ".nojekyll").touch()
        self.stdout.write(f"Built {output}")
