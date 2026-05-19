from django import forms
from .models import Muse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class Museform(forms.ModelForm):
    class Meta:
        model = Muse
        fields = ['photo1','photo2']


class Userform(UserCreationForm):
    class Meta:
        model = User
        fields = ('username','email','password1','password2')
