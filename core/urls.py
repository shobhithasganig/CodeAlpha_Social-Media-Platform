from django.urls import path

from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path('create/', views.create_post, name='create_post'),

    path('like/<int:post_id>/', views.like_post, name='like_post'),

    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),

    path('delete/<int:post_id>/', views.delete_post, name='delete_post'),

    path('profile/<str:username>/', views.profile, name='profile'),

    path('follow/<str:username>/', views.follow_user, name='follow_user'),

    path('signup/', views.signup, name='signup'),

    path('login/', views.user_login, name='login'),

    path('logout/', views.user_logout, name='logout'),

    path('search/', views.search_user, name='search_user'),

    path('delete-profile/', views.delete_profile, name='delete_profile'),

]