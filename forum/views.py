from django.shortcuts import render, get_object_or_404, redirect
from .models import *
from .forms import *
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .customs import custom_staff_required

def staff_required_message(request):
	next_url = request.GET.get('next', '/')
	return render(request, 'SRMessage.html', {'previous_page': next_url})


def topic_list_view(request):
	topics = Topic.objects.filter(is_archived=False)
	filt = request.GET.get('filter', '')
	if filt == 'popular':
		topics = topics.order_by('-likes').distinct()
	if filt == 'newest':
		topics = topics.order_by('-release_date')
	if filt == 'reset':
		topics = Topic.objects.filter(is_archived=False)
	globann = GlobalAnnouncement.objects.all()
	user = request.user
	context = {'topics': topics, 'globann': globann, 'user': user}

	return render(request, 'main.html', context)

def topic_detail_view(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	comments = Comment.objects.filter(topic=topic)
	user = request.user
	if topic.is_archived and not user.is_staff:
		return redirect('topics')

	form = CommentForm()
	related_posts = Topic.objects.filter(is_archived=False).order_by('-release_date')[:3]
	context = {'topic': topic, 'user': user, 'form': form, 'comments': comments, 'related_posts': related_posts}

	return render(request, 'topicdetail.html', context)




@login_required
def topic_like_view(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	like, created = Like.objects.get_or_create(author=request.user, topic=topic)

	if not created:
		like.delete()

	return redirect('topic_detail', topic_id=topic_id)

@login_required
def topic_comment_view(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)

	if request.method == "POST":
		form = CommentForm(request.POST)
		if form.is_valid():
			comment = form.save(commit=False)
			comment.topic = topic
			comment.author = request.user
			comment.save()
			return redirect('topic_detail', topic_id=topic.id)

	else:
		form = CommentForm()

	return render(request, 'topicdetail.html', {'topic': topic, 'form': form})

@login_required
def topic_commentlike_view(request, comment_id):
	comment = get_object_or_404(Comment, id=comment_id)

	like, created = CommentLike.objects.get_or_create(author=request.user, comment=comment)
	if not created:
		like.delete()

	return redirect('topic_detail', topic_id=comment.topic.id)

def user_view(request, id):
	user = get_object_or_404(CustomUser, id=id)
	created_topics = Topic.objects.filter(author=user, is_archived=False)
	commented_topics = Comment.objects.filter(author=user, topic__is_archived=False).select_related('topic')



	return render(request, 'user.html', {
		'user': user,
		'created_topics': created_topics,
		'commented_topics': commented_topics,
	})

@login_required
def topic_create_view(request):
	user = request.user
	if request.method == "POST":
		form = TopicForm(request.POST)
		if form.is_valid():
			Topic.objects.create(
				title=form.cleaned_data['title'],
				content=form.cleaned_data['content'],
				author=user,
			)
			return redirect('topics')
	else:
		form = TopicForm()
	return render(request, 'topicform.html', {'form': form})

def topic_delete_view(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	user = request.user
	if request.user != topic.author and not request.user.is_superuser:
		return redirect('topic_detail', topic_id=topic.id)

	if user.is_superuser or user == topic.author or user.is_helper:
		topic.delete()
		messages.success(request, 'Обсуждение успешно удалено.')
		return redirect('topics')
	else:
		messages.error(request, 'Невозможно удалить')



def comment_delete_view(request, comment_id):
	comment = get_object_or_404(Comment, id=comment_id)
	topic = comment.topic
	user = request.user
	if user.is_superuser or user == comment.author or user.is_helper:
		comment.delete()
		messages.success(request, 'Комментарий успешно удалён.')
		return redirect('topic_detail', topic.id)


def registration_view(request):
	if request.method == 'POST':
		form = RegisterForm(request.POST)
		if form.is_valid():
			try:
				user = CustomUser.objects.create_user(
					username=form.cleaned_data['username'],
					password=form.cleaned_data['password'],
				)
				user.save()
				messages.success(request, 'Регистрация прошла успешно! Вы можете войти.', extra_tags='auth')
				return redirect('login')
			except forms.IntegrityError:

				messages.error(request, 'Пользователь с таким именем уже существует.', extra_tags='auth')
		else:
			messages.error(request, 'Ошибка, заполните поля правильно.', extra_tags='auth')
	else:
		form = RegisterForm()

	return render(request, 'reg.html', {'form': form})



def login_view(request):
	if request.method == "POST":
		form = LoginForm(request.POST)
		if form.is_valid():
			username = form.cleaned_data["username"]
			password = form.cleaned_data["password"]
			user = authenticate(request, username=username, password=password)
			if user is not None:
				login(request, user)
				messages.success(request, "Вы успешно вошли!", extra_tags='auth')
				return redirect('topics')
			else:
				messages.error(request, "Неверное имя пользователя или пароль.", extra_tags='auth')
	else:
		form = LoginForm()

	return render(request, "login.html", {"form": form})

def logout_view(request):
	logout(request)
	messages.success(request, 'Вы вышли с аккаунта', extra_tags='auth')
	return redirect('topics')

@login_required
def edit_topic_view(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	user = request.user
	if topic.is_archived and not user.is_staff:
		return redirect('topics')

	if request.user != topic.author and not request.user.is_superuser:
		return redirect('topic_detail', topic_id=topic.id)

	if request.method == 'POST':
		form = EditTopicForm(request.POST, instance=topic)
		if form.is_valid():
			form.save()
			return redirect('topic_detail', topic_id=topic.id)
	else:
		form = EditTopicForm(instance=topic)

	return render(request, 'edit_topic.html', {'form': form, 'topic': topic})


def edit_comment_view(request, comment_id):
	comment = get_object_or_404(Comment, id=comment_id)
	topic = comment.topic
	if request.user != comment.author and not request.user.is_superuser:
		return redirect('topic_detail', topic_id=topic.id)

	if request.method == 'POST':
		form = EditCommentForm(request.POST, instance=comment)
		if form.is_valid():
			form.save()
			return redirect('topic_detail', topic_id=topic.id)
	else:
		form = EditCommentForm(instance=comment)

	return render(request, 'edit_comment.html', {'form': form, 'comment': comment, 'topic': topic})

# Вьюхи для темы с архивом
# Разархивирование
# Удаление
# Очистка содержимого
# Очистка лайков у топика
# Очистка комментариев у топика
# Полная очистка топика (и тайтл и содержимое и лайки и комменты)

@custom_staff_required
def archive_list(request):
	topics = Topic.objects.filter(is_archived=True)

	return render(request, 'archives.html', {'topics': topics})

@custom_staff_required
def archive_topic(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	topic.is_archived = True
	topic.save()
	messages.success(request, f'Топик {topic.title} помещён в архив.', extra_tags='archive')
	return redirect('topics')

@custom_staff_required
def unarchive_topic(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	topic.is_archived = False
	topic.save()
	messages.success(request, f"Топик '{topic.title}' разархивирован.", extra_tags='archive')
	return redirect('archive_list')

@custom_staff_required
def clear_topic(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	topic.content = "..."
	topic.save()
	messages.success(request, f"Содержание топика '{topic.title}' очищено.", extra_tags='archive')
	return redirect('archive_list')

@custom_staff_required
def clear_comments(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	topic.comments.all().delete()
	messages.success(request, f"Комментарии топика '{topic.title}' очищены.", extra_tags='archive')
	return redirect('archive_list')

@custom_staff_required
def clear_likes(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	topic.likes.all().delete()
	messages.success(request, f"Лайки топика '{topic.title}' очищены.", extra_tags='archive')
	return redirect('archive_list')

@custom_staff_required
def full_clear_topic(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	previous_title = topic.title
	topic.title = "..."
	topic.content = "..."
	topic.likes.all().delete()
	topic.comments.all().delete()
	topic.save()
	messages.success(request, f"Топик '{previous_title}' полностью очищен.", extra_tags='archive')
	return redirect('archive_list')

@custom_staff_required
def delete_topic(request, topic_id):
	topic = get_object_or_404(Topic, id=topic_id)
	topic.delete()
	messages.success(request, f"Топик '{topic.title}' удален.", extra_tags='archive')
	return redirect('archive_list')