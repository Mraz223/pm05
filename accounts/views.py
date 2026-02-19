from django.contrib.auth import login
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods
from django.contrib.auth import logout
from django.shortcuts import redirect

from .forms import RegisterForm, LoginForm


@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.method == "GET":
        form = RegisterForm()
        return render(request, "accounts/register.html", {"form": form})

    form = RegisterForm(request.POST)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return JsonResponse({"ok": True, "redirect_url": "/"})
    return JsonResponse({"ok": False, "errors": form.errors}, status=400)


@require_http_methods(["GET", "POST"])
def login_view(request):
    form = LoginForm(request.POST or None)
    error = None

    if request.method == "POST":
        if form.is_valid():
            login(request, form.cleaned_data["user"])
            return render(request, "accounts/login_success.html")
        else:
            error = form.errors.get('__all__')
            if error:
                error = error[0]

    return render(request, "accounts/login.html", {"form": form, "error": error})


def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("/")
