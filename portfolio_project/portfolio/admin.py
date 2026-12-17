from django.contrib import admin
from .models import Profile, Skill, Project, Education, Experience, GalleryImage, ContactMessage

admin.site.site_header = "Portfolio Content Manager"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage every section of your portfolio"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "headline", "is_visible")
    fieldsets = (
        ("Main profile", {"fields": ("full_name", "headline", "short_bio", "about", "profile_picture", "is_visible")}),
        ("Contact details", {"fields": ("email", "phone", "location")}),
        ("Links", {"fields": ("resume_url", "github_url", "linkedin_url", "instagram_url")}),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "is_visible", "sort_order")
    list_editable = ("featured", "is_visible", "sort_order")
    search_fields = ("title", "summary", "technologies")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "sort_order", "is_visible")
    list_editable = ("level", "sort_order", "is_visible")
    list_filter = ("category", "is_visible")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "period", "sort_order", "is_visible")
    list_editable = ("sort_order", "is_visible")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "period", "sort_order", "is_visible")
    list_editable = ("sort_order", "is_visible")


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("title", "sort_order", "is_visible")
    list_editable = ("sort_order", "is_visible")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    list_editable = ("is_read",)
