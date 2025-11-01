from django.urls import path
from . import views

urlpatterns = [
    path('',views.HomeView.as_view(),name= 'home'),
    path('post/<slug:slug>',views.PostDetailView.as_view(),name='post-detail'),
    path('post-form',views.PostFormView.as_view(),name='post-form'),
    path('post-create',views.PostCreateView.as_view(),name='post-create'),
    path('post-delete/<slug:slug>',views.PostDeleteView.as_view(),name='post-delete'),
    path('post-update/<slug:slug>',views.PostUpdateView.as_view(),name='post-update')
]
