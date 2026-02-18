import re
from django import forms
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

User = get_user_model()

CYRILLIC_RE = re.compile(r'^[А-Яа-яЁё \-]+$')
LOGIN_RE = re.compile(r'^[A-Za-z0-9\-]+$')


class RegisterForm(forms.ModelForm):
    name = forms.CharField(label="Имя", max_length=150)
    surname = forms.CharField(label="Фамилия", max_length=150)
    patronymic = forms.CharField(label="Отчество", max_length=150, required=False)

    login = forms.CharField(label="Логин", max_length=150)
    email = forms.EmailField(label="Email")

    password = forms.CharField(label="Пароль", widget=forms.PasswordInput, min_length=6)
    password_repeat = forms.CharField(label="Повтор пароля", widget=forms.PasswordInput, min_length=6)

    rules = forms.BooleanField(label="Согласие с правилами регистрации")

    class Meta:
        model = User
        fields = ('login', 'email')  # остальные поля мы вручную раскладываем

    def clean_name(self):
        v = self.cleaned_data['name'].strip()
        if not CYRILLIC_RE.match(v):
            raise ValidationError("Разрешены только кириллица, пробел и тире.")
        return v

    def clean_surname(self):
        v = self.cleaned_data['surname'].strip()
        if not CYRILLIC_RE.match(v):
            raise ValidationError("Разрешены только кириллица, пробел и тире.")
        return v

    def clean_patronymic(self):
        v = self.cleaned_data.get('patronymic', '').strip()
        if v and not CYRILLIC_RE.match(v):
            raise ValidationError("Разрешены только кириллица, пробел и тире.")
        return v

    def clean_login(self):
        v = self.cleaned_data['login'].strip()
        if not LOGIN_RE.match(v):
            raise ValidationError("Разрешены только латиница, цифры и тире.")
        if User.objects.filter(username=v).exists():
            raise ValidationError("Такой логин уже занят.")
        return v

    def clean_email(self):
        v = self.cleaned_data['email'].strip().lower()
        if User.objects.filter(email=v).exists():
            raise ValidationError("Этот email уже зарегистрирован.")
        return v

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password')
        p2 = cleaned.get('password_repeat')

        if p1 and len(p1) < 6:
            self.add_error('password', "Пароль должен быть не менее 6 символов.")

        if p1 and p2 and p1 != p2:
            self.add_error('password_repeat', "Пароли не совпадают.")

        if not cleaned.get('rules'):
            self.add_error('rules', "Необходимо согласиться с правилами регистрации.")

        return cleaned


    def save(self, commit=True):
        user = User(
            username=self.cleaned_data['login'],
            email=self.cleaned_data['email'],
            first_name=self.cleaned_data['name'],
            last_name=self.cleaned_data['surname'],
            patronymic=self.cleaned_data.get('patronymic', ''),
        )
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user


class LoginForm(forms.Form):
    login = forms.CharField(label="Логин")
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)

    def clean(self):
        cleaned = super().clean()
        login = cleaned.get('login', '').strip()
        password = cleaned.get('password', '')

        if not login or not password:
            raise ValidationError("Введите логин и пароль.")

        user = authenticate(username=login, password=password)
        if not user:
            raise ValidationError("Неверный логин или пароль.")

        cleaned['user'] = user
        return cleaned

