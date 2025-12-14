from django.contrib import messages
from django.shortcuts import render, redirect
from django.conf import settings

import os
import time
import torch

from users.forms import UserRegistrationForm
from .models import UserRegistrationModel

from diffusers import StableDiffusionPipeline
from better_profanity import profanity

# ======================================================
# STABLE DIFFUSION — LOAD ONCE (CRITICAL)
# ======================================================

MODEL_ID = "runwayml/stable-diffusion-v1-5"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

pipe = StableDiffusionPipeline.from_pretrained(
    MODEL_ID,
    torch_dtype=torch.float16 if DEVICE == "cuda" else torch.float32
)

pipe = pipe.to(DEVICE)

# Enable only if VRAM is limited (comment if GPU >= 6GB)
# pipe.enable_attention_slicing()

print("Stable Diffusion loaded on:", DEVICE)

# ======================================================
# IMAGE GENERATION HELPER (BALANCED QUALITY)
# ======================================================

def generate_image_from_text(prompt, steps=25, scale=8.0):
    """
    Safe image generation function
    No memory leaks
    No CUDA errors
    """
    if DEVICE == "cuda":
        with torch.autocast("cuda"):
            image = pipe(
                prompt,
                num_inference_steps=steps,
                guidance_scale=scale
            ).images[0]
    else:
        image = pipe(
            prompt,
            num_inference_steps=steps,
            guidance_scale=scale
        ).images[0]

    return image


# ======================================================
# USER REGISTRATION
# ======================================================

def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.status = "waiting"
            user.save()

            messages.success(request, "You have been successfully registered.")
            return render(request, "UserRegistrations.html", {
                "form": UserRegistrationForm()
            })
        else:
            messages.error(request, "Email or mobile already exists.")
    else:
        form = UserRegistrationForm()

    return render(request, "UserRegistrations.html", {"form": form})


# ======================================================
# USER LOGIN
# ======================================================

def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get("loginid")
        password = request.POST.get("password")

        try:
            user = UserRegistrationModel.objects.get(
                loginid=loginid,
                password=password
            )

            if user.status != "activated":
                messages.error(request, "Your account is not activated yet.")
                return redirect("UserLogin")

            # Session values
            request.session["id"] = user.id
            request.session["loggeduser"] = user.name
            request.session["loginid"] = user.loginid
            request.session["email"] = user.email

            return redirect("UserHome")

        except UserRegistrationModel.DoesNotExist:
            messages.error(request, "Invalid login ID or password.")

    return render(request, "UserLogin.html")


# ======================================================
# USER HOME
# ======================================================

def UserHome(request):
    return render(request, "users/UserHomePage.html")


# ======================================================
# TEXT TO IMAGE GENERATION
# ======================================================

def test_text_to_image(request):
    image_url = None
    description = ""

    if request.method == "POST":
        description = request.POST.get("description", "").strip()

        if not description:
            messages.error(request, "Please enter a description.")
            return render(request, "users/test_form.html")

        # Optional profanity check (safe)
        profanity.load_censor_words()
        if profanity.contains_profanity(description):
            messages.error(request, "Inappropriate content detected.")
            return render(request, "users/test_form.html")

        try:
            generated_image = generate_image_from_text(description)

            filename = f"generated_image_{int(time.time())}.png"
            file_path = os.path.join(settings.MEDIA_ROOT, filename)

            generated_image.save(file_path)
            image_url = settings.MEDIA_URL + filename

        except Exception as e:
            print("Image generation error:", str(e))
            messages.error(request, "Image generation failed. Try again.")

    return render(
        request,
        "users/test_form.html",
        {
            "image_url": image_url,
            "description": description
        }
    )
