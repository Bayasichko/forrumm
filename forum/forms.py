from django import forms
from forum.models import Comment, Topic
from django.contrib.auth import get_user_model
User = get_user_model()

class CommentForm(forms.ModelForm):

	class Meta:
		model = Comment
		fields = ['content']

		labels = {
			'content': ''
		}
		widgets = {
			'content': forms.Textarea(attrs={
				'rows': 4,
				'cols': 50,
				'style': 'width: 730px; height: 140px; resize: none;',
				'placeholder': 'Ваш комментарий...'
				}
			)
		}


class TopicForm(forms.ModelForm):
	class Meta:
		model = Topic
		fields = ['title', 'content']
		labels = {
			'title': 'Заголовок',
			'content': 'Содержание'
		}
		widgets = {
			'title': forms.TextInput(attrs={
				'style': 'width: 730px; height: 40px; font-size: 16px; padding: 5px;'
			}),
			'content': forms.Textarea(attrs={
				'id': 'hiddenContent',
				'style': 'width: 730px; height: 200px; resize: none; font-size: 16px; padding: 5px;'
			})
		}



class EditTopicForm(forms.ModelForm):
	def __init__(self, *args, **kwargs):
		user = kwargs.pop('user', None)
		super().__init__(*args, **kwargs)

		if not user or not user.is_superuser:
			self.fields.pop('is_important')

	class Meta:
		model = Topic
		fields = ['title', 'content', 'is_important']
		labels = {
			'title': 'Заголовок',
			'content': 'Содержание',
			'is_important': 'Пометить как важное',
		}
		widgets = {
			'content': forms.Textarea(attrs={'rows': 4, 'cols': 50, 'style': 'width: 730px; height: 140px; resize: none;', 'placeholder': 'Введите содержание темы...'}),
			'title': forms.TextInput(attrs={'placeholder': 'Введите заголовок темы...', 'style': 'width: 580px;'}),
		}

class EditCommentForm(forms.ModelForm):
	class Meta:
		model = Comment
		fields = ['content']
		labels = {
			'content': 'Содержимое',
		}
		widgets = {
			'content': forms.Textarea(attrs={'rows': 4, 'cols': 50, 'style': 'width: 580px; height: 140px; resize: none;', 'placeholder': 'Введите содержание...'}),
		}

class RegisterForm(forms.Form):
	username = forms.CharField(max_length=20, required=True)
	password = forms.CharField(widget=forms.PasswordInput)
	password_confirm = forms.CharField(widget=forms.PasswordInput)

	def clean(self):
		cleaned_data = super().clean()
		password = cleaned_data['password']
		password_confirm = cleaned_data['password_confirm']

		if password != password_confirm:
			raise forms.ValidationError('Пароли не совпадают')

		return cleaned_data



class UsernameChangeForm(forms.ModelForm):
	class Meta:
		model = User
		fields = ['username']

	def clean_username(self):
		username = self.cleaned_data.get('username')
		if User.objects.filter(username=username).exists():
			raise forms.ValidationError("Этот никнейм уже занят.")
		return username


class LoginForm(forms.Form):
	username = forms.CharField(max_length=20, required=True, label='Имя пользователя')
	password = forms.CharField(widget=forms.PasswordInput, label='Пароль')

class GlobalAnnouncementForm(forms.Form):
	ann = forms.CharField(max_length=100)


