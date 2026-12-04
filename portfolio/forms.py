from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """Validated contact form for portfolio inquiries."""

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Your full name',
                'autocomplete': 'name',
                'required': True,
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'you@example.com',
                'autocomplete': 'email',
                'required': True,
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'Project inquiry, collaboration, or hello',
            }),
            'message': forms.Textarea(attrs={
                'placeholder': 'Tell me about your project, timeline, or idea...',
                'rows': 5,
                'required': True,
            }),
        }

    def clean_name(self):
        name = self.cleaned_data.get('name', '').strip()
        if len(name) < 2:
            raise forms.ValidationError('Please enter your name (at least 2 characters).')
        return name

    def clean_message(self):
        message = self.cleaned_data.get('message', '').strip()
        if len(message) < 10:
            raise forms.ValidationError('Please share a brief message (at least 10 characters).')
        return message
