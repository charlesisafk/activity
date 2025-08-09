from django import forms
from django.utils.lorem_ipsum import words


class TweetForm(forms.Form):
    content = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Enter your tweet',
    }))
    image = forms.ImageField(required=False, widget=forms.ClearableFileInput(attrs={
        'class': 'form-control-file',
    }))
    def clean_content(self):
        content = self.cleaned_data['content']
        banned_words = ['bobo', 'fuck', 'shit']
        content_lower = content.lower()
        for word in banned_words:
            if word in content_lower:
                raise forms.ValidationError(f"The word '{word}' is banned.")
        return content