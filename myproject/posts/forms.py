from django import forms
from . import models

class CreatePost(forms.ModelForm):
    class Meta:  # we must call this Meta
        model = models.Post
        fields = ['title', 'body', 'slug', 'banner']