from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import RegistroForm
from django.contrib.auth.models import User
from .models import Perfil
from django.shortcuts import render, redirect
from .forms import UserEditform, PerfilEditform
class SignUpView(CreateView):
    form_class = RegistroForm
    success_url = reverse_lazy("login") 
    template_name = "registration/signup.html"
class ProfileView(LoginRequiredMixin, DetailView):
    model = User
    template_name = "registration/profile.html"
    context_object_name = "perfil_usuario"

    def get_object(self):
        return self.request.user
    
def editar_perfil(request):
    user = request.user
    
    perfil, created = Perfil.objects.get_or_create(user=user)
    
    if request.method == 'POST':
        user_form = UserEditform(request.POST, instance=user)
        perfil_form = PerfilEditform(request.POST, request.FILES, instance=perfil)
        
        if user_form.is_valid() and perfil_form.is_valid():
            user_form.save()
            perfil_form.save()
            return redirect('profile')
    else:
        user_form = UserEditform(instance=user)
        perfil_form = PerfilEditform(instance=perfil)
        
    return render(request, 'registration/edit_profile.html', {
        'user_form': user_form,
        'perfil_form': perfil_form
    })