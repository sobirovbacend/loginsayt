from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .models import *

class UserLoginForm(AuthenticationForm):
    username = forms.CharField(label='login',widget=forms.TextInput(attrs={'class':'form-control'}))
    password = forms.CharField(label='password', widget=forms.PasswordInput(attrs={'class':'form-control'}))

    class Meta:
        model = User
        fields = ('username', 'password',)


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['title', 'context', 'price', 'count', 'category', 'photo']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter product name'}),
            'context': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter description'}),
            'price': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter price'}),
            'count': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter stock count'}),
            'category': forms.Select(attrs={'class': 'custom-select tm-select-accounts'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['title','photo']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Category name'}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }