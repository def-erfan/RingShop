from django.contrib import admin
from django.apps import apps

from django.db import models
from django_json_widget.widgets import JSONEditorWidget
from .models import Ring, ImagePack


@admin.register(ImagePack)
class ImagePackAdmin(admin.ModelAdmin):
    filter_horizontal = ("images",)


@admin.register(Ring)
class RingAdmin(admin.ModelAdmin):
    formfield_overrides = {
        models.JSONField: {
            "widget": JSONEditorWidget(
                options={
                    "mode": "tree",
                }
            ),
        },
    }

for m in apps.get_app_config("base").get_models():
    if m in [Ring, ImagePack]:
        continue
    admin.site.register(m)