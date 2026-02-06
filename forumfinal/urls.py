from django.contrib import admin
from django.urls import path
from forum.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('staff-required/', staff_required_message, name='staff_required_message'),
    path('topics/', topic_list_view, name='topics'),
    path('topics/<int:topic_id>/', topic_detail_view, name='topic_detail'),
    path('like_topic/<int:topic_id>/', topic_like_view, name='like_topic'),
    path('comment_topic/<int:topic_id>/', topic_comment_view, name='comment_topic'),
    path('topic_create/', topic_create_view, name='topic_create'),
    path('comment_like/<int:comment_id>/', topic_commentlike_view, name='comment_like'),
    path('user/<int:id>/', user_view, name='user_view'),
    path('accounts/register/', registration_view, name='register'),
    path('accounts/login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('topics/<int:topic_id>/edit/', edit_topic_view, name='edit_topic'),
    path('comments/<int:comment_id>/edit/', edit_comment_view, name='edit_comment'),
    path('comments/<int:comment_id>/delete', comment_delete_view, name='delete_comment'),
    path('topics/<int:topic_id>/delete/', topic_delete_view, name='delete_topic'),
    # Архивное
    path('archives/', archive_list, name='archive_list'),
    path('unarchive/<int:topic_id>/', unarchive_topic, name='unarchive_topic'),
    path('archive/<int:topic_id>/', archive_topic, name='archive_topic'),
    path('clear-topic/<int:topic_id>/', clear_topic, name='clear_topic'),
    path('clear-comments/<int:topic_id>/', clear_comments, name='clear_comments'),
    path('clear-likes/<int:topic_id>/', clear_likes, name='clear_likes'),
    path('full-clear/<int:topic_id>/', full_clear_topic, name='full_clear_topic'),
    path('delete/<int:topic_id>/', delete_topic, name='delete_topic_archive'),
]
