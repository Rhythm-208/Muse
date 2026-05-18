from django import forms
from .models import Muse

class Museform(forms.ModelForm):
    class Meta:
        model = Muse
        fields = ['photo1','photo2']
