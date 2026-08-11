import tempfile
from django.shortcuts import render
from django.views.generic import DetailView, View
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.conf import settings
from .models import CVSettings
from apps.core.models import Profile

class CVDetailView(DetailView):
    model = CVSettings
    template_name = 'cv/cv_container.html'
    context_object_name = 'cv'

    def get_object(self, queryset=None):
        return CVSettings.load()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        cv = self.get_object()
        
        # Pull selected items ordered appropriately
        context['experiences'] = cv.selected_experiences.all().order_by('-start_date')
        context['projects'] = cv.selected_projects.all().order_by('order', '-start_date')
        
        # Group selected skills by category
        skills = cv.selected_skills.all().select_related('category')
        categories = {}
        for s in skills:
            categories.setdefault(s.category, []).append(s)
        context['skills_by_category'] = categories
        
        context['education'] = cv.selected_education.all().order_by('-start_date')
        context['achievements'] = cv.selected_achievements.all().order_by('order', '-date')
        context['profile'] = Profile.load()
        return context

class CVDownloadPDFView(View):
    def get(self, request, *args, **kwargs):
        cv = CVSettings.load()
        profile = Profile.load()
        
        # Query selected data
        experiences = cv.selected_experiences.all().order_by('-start_date')
        projects = cv.selected_projects.all().order_by('order', '-start_date')
        
        skills = cv.selected_skills.all().select_related('category')
        skills_by_category = {}
        for s in skills:
            skills_by_category.setdefault(s.category, []).append(s)
            
        education = cv.selected_education.all().order_by('-start_date')
        achievements = cv.selected_achievements.all().order_by('order', '-date')
        
        context = {
            'cv': cv,
            'profile': profile,
            'experiences': experiences,
            'projects': projects,
            'skills_by_category': skills_by_category,
            'education': education,
            'achievements': achievements,
            'is_pdf': True,
        }

        # Render layout according to selected template
        template_name = f"cv/templates/{cv.cv_template}.html"
        html_string = render_to_string(template_name, context, request=request)

        # Generate response header
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="CV_{profile.name.replace(" ", "_")}.pdf"'

        # Try to generate using WeasyPrint
        try:
            from weasyprint import HTML
            # Compile using WeasyPrint
            HTML(string=html_string, base_url=request.build_absolute_uri('/')).write_pdf(response)
            return response
        except (ImportError, Exception) as weasy_err:
            # Fallback to xhtml2pdf if WeasyPrint fails due to missing C-binaries on local Windows environment
            print(f"[PDF Warning] WeasyPrint error: {weasy_err}. Falling back to xhtml2pdf.")
            try:
                import xhtml2pdf.pisa as pisa
                pisa_status = pisa.CreatePDF(html_string, dest=response)
                if not pisa_status.err:
                    return response
            except Exception as pisa_err:
                print(f"[PDF Error] Fallback xhtml2pdf failed: {pisa_err}")
                
            # If both fail, return fallback direct printing layout page
            return HttpResponse(
                "PDF generator could not compile layout on local host due to missing library binaries. "
                "Please use Ctrl+P inside the browser on /cv/ page, or deploy to Render to generate.",
                status=500
            )
