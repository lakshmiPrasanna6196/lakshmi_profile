from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .models import Profile, Skill, Project, Education, Experience, GalleryImage, ContactMessage


def home(request):
    profile = Profile.objects.filter(is_visible=True).first()
    context = {
        "profile": profile,
        "skills": Skill.objects.filter(is_visible=True),
        "projects": Project.objects.filter(is_visible=True),
        "education_items": Education.objects.filter(is_visible=True),
        "experience_items": Experience.objects.filter(is_visible=True),
        "gallery_images": GalleryImage.objects.filter(is_visible=True),
    }
    return render(request, "portfolio/home.html", context)


@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message_text = request.POST.get("message", "").strip()

    if not all([name, email, message_text]):
        messages.error(request, "Please complete your name, email, and message.")
        return redirect("home")
    if len(message_text) > 5000:
        messages.error(request, "Your message is too long. Please keep it under 5,000 characters.")
        return redirect("home")

    ContactMessage.objects.create(
        name=name, email=email, subject=subject, message=message_text
    )
    messages.success(request, "Thank you! Your message has been received.")
    return redirect("home")
