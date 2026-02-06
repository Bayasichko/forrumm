from .models import *
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'is_helper', 'is_staff', 'is_superuser')

    fieldsets = list(UserAdmin.fieldsets)

    permissions_fields = list(UserAdmin.fieldsets[2][1]["fields"])

    permissions_fields.insert(3, "is_helper")

    fieldsets[2] = ("Права доступа", {"fields": tuple(permissions_fields)})


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Topic)
admin.site.register(Comment)
admin.site.register(Like)
admin.site.register(GlobalAnnouncement)
admin.site.register(CommentLike)
