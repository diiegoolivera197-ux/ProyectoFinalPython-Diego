from django.urls import path
from .views import HomeView, about, PostList, PostCreateView, PostDetail, PostUpdateView, PostDeleteView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', about, name='about'),
    path('pages/', PostList.as_view(), name='post_list'),
    path('pages/create/', PostCreateView.as_view(), name='post_create'),
    path('pages/<int:pk>/', PostDetail.as_view(), name='post_detail'),
    path('pages/<int:pk>/update/', PostUpdateView.as_view(), name='post_update'),
    path('pages/<int:pk>/delete/', PostDeleteView.as_view(), name='post_delete'),
]