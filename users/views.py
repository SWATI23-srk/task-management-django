from django.shortcuts import render, redirect
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from .forms import UserRegisterForm


from django.contrib.auth.decorators import login_required
from django.shortcuts import render

# @login_required
def home(request):
    return render(request, 'home.html')


class RegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        messages.success(self.request, 'Account created successfully! You are now logged in.')
        return redirect('home')

    def form_invalid(self, form):
        messages.error(self.request, 'Error creating account. Please correct the provided info.')
        return super().form_invalid(form)

    def login_view(request):
        if request.user.is_authenticated:
            return redirect('task_list')
    
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('task_list')
            else:
                messages.error(request, "Invalid username or password")

        return render(request, 'users/login.html')

class CustomLoginView(LoginView):  # <-- Capital 'V'
    form_class = AuthenticationForm
    template_name = 'users/login.html'
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, 'Login successful!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Login failed. Please check your credentials.')
        return super().form_invalid(form)


class CustomLogoutView(LogoutView):
    template_name = 'users/logout.html'

    def dispatch(self, request, *args, **kwargs):
        messages.info(self.request, 'You have been successfully logged out.')
        return super().dispatch(request, *args, **kwargs)
