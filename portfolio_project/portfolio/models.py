from django.db import models
from django.utils.text import slugify


class Profile(models.Model):
    """Create one profile record in Admin; it powers the whole portfolio."""
    full_name = models.CharField(max_length=120, default="Your Name")
    headline = models.CharField(max_length=180, default="Student | Developer | Creator")
    short_bio = models.TextField(blank=True, help_text="A short introduction shown in the hero section.")
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    resume_url = models.URLField(blank=True, help_text="Optional link to your CV/resume.")
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    is_visible = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    name = models.CharField(max_length=80)
    level = models.PositiveSmallIntegerField(default=75, help_text="A display value from 0 to 100.")
    category = models.CharField(max_length=80, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=140)
    slug = models.SlugField(max_length=160, unique=True, blank=True)
    summary = models.TextField()
    details = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    live_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    technologies = models.CharField(max_length=240, blank=True, help_text="Separate items with commas.")
    featured = models.BooleanField(default=False)
    is_visible = models.BooleanField(default=True)
    created_at = models.DateField(blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-featured", "-id"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or "project"
            slug = base
            counter = 2
            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Education(models.Model):
    institution = models.CharField(max_length=160)
    qualification = models.CharField(max_length=160)
    period = models.CharField(max_length=80, blank=True, help_text="Example: 2023 – 2026")
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.qualification} — {self.institution}"


class Experience(models.Model):
    role = models.CharField(max_length=140)
    organization = models.CharField(max_length=160)
    period = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-id"]

    def __str__(self):
        return f"{self.role} — {self.organization}"


class GalleryImage(models.Model):
    title = models.CharField(max_length=120)
    image = models.ImageField(upload_to="gallery/")
    caption = models.CharField(max_length=220, blank=True)
    sort_order = models.PositiveIntegerField(default=0)
    is_visible = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "-id"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.created_at:%Y-%m-%d}"
