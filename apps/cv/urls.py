from django.urls import path
from .views import CVDetailView, CVDownloadPDFView

app_name = 'cv'

urlpatterns = [
    path('', CVDetailView.as_view(), name='cv_detail'),
    path('download/', CVDownloadPDFView.as_view(), name='cv_download'),
]
