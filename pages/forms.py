from django import forms
from .models import Post
from ckeditor.widgets import CKEditorWidget

class PostForm(forms.ModelForm):
    cuerpo = forms.CharField(widget=CKEditorWidget()) 

    class Meta:
        model = Post
        fields = ['titulo', 'subtitulo', 'cuerpo', 'imagen']