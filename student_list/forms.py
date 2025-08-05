from django import forms
from .models import User


class UserForm(forms.ModelForm):
    class Meta:
        model= student_list
        fields="__all__"
