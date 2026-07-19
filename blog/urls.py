from django.urls import path
from .views import (
    home_view,
    login_view,
    register_view,
    logout_view,
    my_profile_view,
    edit_profile_view,
    delete_avatar_view,
    create_post_view,
    delete_post_view,
    toggle_like_view,
    add_comment_view,
    search_view,
    clear_search_history_view,
    delete_search_item_view,
    channel_profile_view,
    toggle_follow_view,
)

urlpatterns = [
    path('', home_view, name='home'),

    # auth
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),

    # posts
    path('post/create/', create_post_view, name='create_post'),
    path('post/<uuid:post_id>/delete/', delete_post_view, name='delete_post'),
    path('post/<uuid:post_id>/like/', toggle_like_view, name='toggle_like'),
    path('post/<uuid:post_id>/comment/', add_comment_view, name='add_comment'),

    # search
    path('search/', search_view, name='search'),
    path('search/history/clear/', clear_search_history_view, name='clear_search_history'),
    path('search/history/<uuid:item_id>/delete/', delete_search_item_view, name='delete_search_item'),

    # profile
    path('profile/', my_profile_view, name='my_profile'),
    path('profile/edit/', edit_profile_view, name='edit_profile'),
    path('profile/avatar/delete/', delete_avatar_view, name='delete_avatar'),
    path('u/<str:username>/', channel_profile_view, name='channel_profile'),
    path('u/<str:username>/follow/', toggle_follow_view, name='toggle_follow'),
]
