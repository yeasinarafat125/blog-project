from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('blog/', views.PostListView.as_view(), name='post_list'),
    path('blog/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path('blog/<slug:slug>/like/', views.like_post, name='like_post'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('post/new/', views.PostCreateView.as_view(), name='post_create'),
    path('post/<slug:slug>/edit/', views.PostUpdateView.as_view(), name='post_update'),
    path('post/<slug:slug>/delete/', views.PostDeleteView.as_view(), name='post_delete'),
    path('tags/<slug:tag_slug>/', views.tagged_posts, name='tagged_posts'),
    path('register/', views.register, name='register'),
    path('blog/user/<str:username>/', views.UserPostListView.as_view(), name='user_posts'),
]