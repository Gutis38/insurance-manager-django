from django.urls import path
from . import views

urlpatterns = [
    path("", views.InsuredPersonListView.as_view(), name="insured-list"),
    path("insured/<int:pk>/", views.InsuredPersonDetailView.as_view(), name="insured-detail"),
    path("insured/new/", views.InsuredPersonCreateView.as_view(), name="insured-create"),
    path("insured/<int:pk>/edit/", views.InsuredPersonUpdateView.as_view(), name="insured-update"),
    path("insured/<int:pk>/delete/", views.InsuredPersonDeleteView.as_view(), name="insured-delete"),
    path("insured/<int:person_pk>/insurance/new/", views.InsuranceCreateView.as_view(), name="insurance-create"),
]

