from django import forms
from django.utils.translation import gettext_lazy as _
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    # Honeypot spam protection field (hidden via CSS)
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'style': 'display:none !important;', 'tabindex': '-1', 'autocomplete': 'off'}),
        label=""
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input', 
                'placeholder': _('Your Name'),
                'id': 'contact_name_input'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input', 
                'placeholder': _('Your Email'),
                'id': 'contact_email_input'
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-input', 
                'placeholder': _('Subject'),
                'id': 'contact_subject_input'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-input form-textarea', 
                'placeholder': _('Your Message'),
                'id': 'contact_message_input',
                'rows': 5
            }),
        }

    def clean(self):
        cleaned_data = super().clean()
        # If the hidden honeypot field is filled, reject the submission silently or via validation error
        honeypot = cleaned_data.get('website')
        if honeypot:
            raise forms.ValidationError(_("Spam bot detected!"))
        return cleaned_data
