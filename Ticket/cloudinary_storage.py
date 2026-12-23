
import os
import cloudinary
import cloudinary.uploader
import cloudinary.api

from django.core.files.storage import Storage
from django.core.files.base import ContentFile


class CloudinaryMediaStorage(Storage):

    def __init__(self):
        cloudinary.config(
            cloud_name=os.environ.get("CLOUDINARY_CLOUD_NAME"),
            api_key=os.environ.get("CLOUDINARY_API_KEY"),
            api_secret=os.environ.get("CLOUDINARY_API_SECRET"),
            secure=True
        )

    def _save(self, name, content):
        result = cloudinary.uploader.upload(
            content,
            public_id=name.rsplit(".", 1)[0],
            resource_type="image",
            overwrite=True
        )
        return result["public_id"] + "." + result.get("format", "jpg")

    def _open(self, name, mode="rb"):
        import requests

        url = self.url(name)
        response = requests.get(url)
        response.raise_for_status()
        return ContentFile(response.content)

    def exists(self, name):
        try:
            cloudinary.api.resource(
                name.rsplit(".", 1)[0],
                resource_type="image"
            )
            return True
        except Exception:
            return False

    def url(self, name):
        return cloudinary.CloudinaryImage(
            name.rsplit(".", 1)[0]
        ).build_url(secure=True)

    def delete(self, name):
        cloudinary.uploader.destroy(
            name.rsplit(".", 1)[0],
            resource_type="image"
        )
