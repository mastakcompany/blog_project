from django.contrib.auth.views import LoginView
from django.views.generic import DetailView, UpdateView, CreateView
from users_app.models import Profile
from django.urls import reverse_lazy
from users_app.forms import CustomLoginForm, CustomUserCreationForm


class ProfileDetailView(DetailView):
    model = Profile
    template_name = 'users/profile_detail.html'

    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(
            user=self.request.user
        )
        return profile


class ProfileUpdateView(UpdateView):
    model = Profile
    fields = ['bio', 'social_link', 'avatar']
    template_name = 'users/profile_update.html'
    success_url = reverse_lazy('users:profile_detail')

    def get_object(self, queryset=None):
        profile, created = Profile.objects.get_or_create(
            user=self.request.user
        )
        return profile


class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('blog:index_page')


class CustomLoginView(LoginView):
    form_class = CustomLoginForm
