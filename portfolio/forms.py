from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    """The Contact page form. A ModelForm builds its fields from ContactMessage,
    checks the input (for example, that the email looks real) and saves it."""

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'message']
        error_messages = {
            'name': {'required': 'Please add your name.'},
            'email': {'required': 'Please add your email.', 'invalid': 'Please enter a valid email.'},
            'message': {'required': 'Please add a message.'},
        }
