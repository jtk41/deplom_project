from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Users, Lobbys, Roles

class RegisterForm(UserCreationForm):
    name = forms.CharField(max_length=50, required=True, label='Имя')
    surname = forms.CharField(max_length=255, required=True, label='Фамилия')
    father_name = forms.CharField(max_length=255, required=False, label='Отчество')
    nickname = forms.CharField(max_length=50, required=True, label='Никнейм')
    email = forms.EmailField(required=True, label='Email')
    
    class Meta:
        model = Users
        fields = ('nickname', 'name', 'surname', 'father_name', 'email', 'password1', 'password2')
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.name = self.cleaned_data['name']
        user.surname = self.cleaned_data['surname']
        user.father_name = self.cleaned_data['father_name']
        user.email = self.cleaned_data['email']
        user.set_password(self.cleaned_data['password1'])
        user.role = Roles.objects.get(role_name='Авторизированный пользователь')
        
        if commit:
            user.save()
        return user


class CreateLobbyForm(forms.ModelForm):
    class Meta:
        model = Lobbys
        fields = ('lobby_name', 'password', 'lobby_type')
        widgets = {
            'password': forms.PasswordInput(render_value=False),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password'].required = False
        self.fields['password'].help_text = 'Оставьте пустым для открытого лобби'


class JoinLobbyForm(forms.Form):
    password = forms.CharField(
        widget=forms.PasswordInput(render_value=False),
        required=False,
        label='Пароль'
    )