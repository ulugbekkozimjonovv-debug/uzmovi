from django import forms
from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model, login, logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST


class RegistrationForm(forms.Form):
    username = forms.CharField(
        label="Foydalanuvchi nomi",
        max_length=150,
    )
    email = forms.EmailField(label="Email")
    password = forms.CharField(
        label="Parol",
        widget=forms.PasswordInput,
        min_length=8,
    )
    confirm_password = forms.CharField(
        label="Parolni tasdiqlash",
        widget=forms.PasswordInput,
        min_length=8,
    )

    def clean_username(self):
        username = self.cleaned_data["username"]
        user_model = get_user_model()
        if user_model.objects.filter(username=username).exists():
            raise forms.ValidationError("Bu foydalanuvchi nomi band.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"]
        user_model = get_user_model()
        if user_model.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Bu email allaqachon ro'yxatdan o'tgan.")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Parollar bir-biriga mos kelmadi.")
        return cleaned_data


def sign_in(request):
    if request.method == "POST":
        identifier = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(
            request,
            username=identifier,
            password=password,
        )

        if user is None and identifier:
            account = get_user_model().objects.filter(
                email__iexact=identifier,
            ).first()
            if account is not None:
                user = authenticate(
                    request,
                    username=account.get_username(),
                    password=password,
                )

        if user is not None:
            login(request, user)
            return redirect("home")

        messages.error(request, "Login yoki parol xato.")

    return redirect("home")


@require_POST
def sign_out(request):
    logout(request)
    return redirect("home")


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user_model = get_user_model()
            user = user_model.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )
            authenticated_user = authenticate(
                request,
                username=user.username,
                password=form.cleaned_data["password"],
            )
            if authenticated_user is not None:
                login(request, authenticated_user)
                messages.success(
                    request,
                    "Ro'yxatdan o'tdingiz. Hisobingizga kirildi.",
                )
                return redirect("home")

            messages.error(request, "Hisob yaratildi, lekin tizimga kirib bo'lmadi.")
            return redirect("register")
    else:
        form = RegistrationForm()

    return render(request, "register.html", {"form": form})
