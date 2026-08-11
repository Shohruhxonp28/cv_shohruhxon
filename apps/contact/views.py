import threading
from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils.translation import gettext as _
from .forms import ContactForm
from .services import send_telegram_message, append_to_google_sheet

class ContactView(FormView):
    template_name = 'contact/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact:contact')

    def form_valid(self, form):
        contact_message = form.save()
        
        # Send data to third-party services in background to not block the request
        def notify_services():
            send_telegram_message(
                contact_message.name, 
                contact_message.email, 
                contact_message.phone, 
                contact_message.message
            )
            append_to_google_sheet(
                contact_message.name, 
                contact_message.email, 
                contact_message.phone, 
                contact_message.message,
                contact_message.created_at
            )
            
        threading.Thread(target=notify_services).start()
        
        messages.success(self.request, _("Sizning xabaringiz muvaffaqiyatli yuborildi. Rahmat!"))
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, _("Iltimos, formani to'g'ri to'ldiring."))
        return super().form_invalid(form)
