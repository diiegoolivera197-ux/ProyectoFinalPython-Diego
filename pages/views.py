from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView, CreateView ,UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

# Clase Basada en Vista para el Home
class HomeView(TemplateView):
    template_name = "pages/home.html"

# Vista común con función para el About
def about(request):
    return render(request, "pages/about.html")

class PostList(ListView):
    model = Post
    template_name = "pages/post_list.html"
    context_object_name = "posts" 
    def get_queryset(self):
        query =self.request.GET.get("search")
        if query:
            return Post.objects.filter(titulo__icontains=query)
        return Post.objects.all()
class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "pages/post_form.html"
    success_url = reverse_lazy('post_list')
    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)
def form_valid(self, form):
    form.instance.autor = self.request.user
    return super().form_valid(form)
class PostDetail(DetailView):
    model = Post
    template_name = "pages/post_detail.html"
class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = "pages/post_form.html"
    success_url = reverse_lazy('post_list')
class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = "pages/post_confirm_delete.html"
    success_url = reverse_lazy('post_list')
    
