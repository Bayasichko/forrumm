from django.db import models
from django.contrib.auth.models import User
from django.conf import settings
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
	is_helper = models.BooleanField(
		default=False,
		verbose_name='Модератор',
		help_text='Отметьте, если пользователь является помощником на форуме.'
	)


class Topic(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		null=True,
		blank=True
	)
	title = models.CharField(max_length=50)
	content = models.TextField(max_length=2500, blank=False, null=False)
	release_date = models.DateTimeField(auto_now_add=True)
	update_date = models.DateTimeField(auto_now=True)
	is_important = models.BooleanField(default=False, verbose_name='Важный')
	is_archived = models.BooleanField(default=False, verbose_name="Архивирован")
	archived_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата архивирования")

	class Meta:
		ordering = ['-is_important', 'id']
		verbose_name = "Топик"
		verbose_name_plural = "Топики"


	def shorten_content(self):
		return self.content[:50] + '...' if len(self.content) > 50 else self.content

	def count_likes(self):
		return self.likes.count()

	def comment_count(self):
		return self.comments.count()

	def have_liked(self, user):
		return self.likes.filter(topic=self, user=user).exists()

	def __str__(self):
		return f"{self.title} - {self.release_date}"



class Comment(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		null=True,
		blank=True
	  )
	topic = models.ForeignKey(
		Topic,
		on_delete=models.CASCADE,
		null=True,
		blank=True,
		related_name="comments"
	  )
	content = models.TextField(max_length=500)
	release_date = models.DateTimeField(auto_now_add=True)

	def shorten_content(self):
		return self.content[:50] + '...' if len(self.content) > 50 else self.content

	def count_likes_oncomment(self):
		return self.commentlike.count()

	def have_likedcomment(self, user):
		return self.commentlike.filter(author=user).exists()

	def __str__(self):
		return f"{self.author} прокомментировал пост {self.topic.title}"

class CommentLike(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		null=True,
		blank=True
	)
	comment = models.ForeignKey(
		Comment,
		on_delete=models.CASCADE,
		null=True,
		blank=True,
		related_name="commentlike"
	)

	def __str__(self):
		return f'{self.author} апнул коммент {self.comment.author}'


class Like(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		null=True,
		blank=True
	  )
	topic = models.ForeignKey(
		Topic,
		on_delete=models.CASCADE,
		null=True,
		blank=True,
		related_name="likes"
	  )

	def __str__(self):
		return f'{self.author.username} апнул пост "{self.topic.title}"'

class GlobalAnnouncement(models.Model):
	author = models.ForeignKey(
		settings.AUTH_USER_MODEL,
		on_delete=models.CASCADE,
		null=True,
		blank=True
	)
	ann = models.CharField(max_length=50)

	def __str__(self):
		return f'{self.author.username}: {self.ann}'




