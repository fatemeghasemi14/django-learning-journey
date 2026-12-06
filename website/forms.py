from django import forms
from django.forms import ModelForm
from website.models import Contact, Newsletter

class ContactForm(ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'

class NewsletterForm(forms.ModelForm):

    class Meta:
        model = Newsletter
        fields = '__all__'