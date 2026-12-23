from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import InsuranceForm, InsuredPersonForm
from .models import Insurance, InsuredPerson


class InsuredPersonListView(ListView):
    model = InsuredPerson
    template_name = "insurance/insured_list.html"
    context_object_name = "insured_list"
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        query = self.request.GET.get("q")
        if query:
            queryset = queryset.filter(
                Q(first_name__icontains=query)
                | Q(last_name__icontains=query)
                | Q(email__icontains=query)
                | Q(city__icontains=query)
            )
        return queryset


class InsuredPersonDetailView(DetailView):
    model = InsuredPerson
    template_name = "insurance/insured_detail.html"
    context_object_name = "person"

    def get_queryset(self):
        return super().get_queryset().prefetch_related("insurances__claims")


class InsuredPersonCreateView(CreateView):
    model = InsuredPerson
    form_class = InsuredPersonForm
    template_name = "insurance/insured_form.html"
    success_url = reverse_lazy("insured-list")


class InsuredPersonUpdateView(UpdateView):
    model = InsuredPerson
    form_class = InsuredPersonForm
    template_name = "insurance/insured_form.html"

    def get_success_url(self):
        return reverse_lazy("insured-detail", kwargs={"pk": self.object.pk})


class InsuredPersonDeleteView(DeleteView):
    model = InsuredPerson
    template_name = "insurance/insured_confirm_delete.html"
    success_url = reverse_lazy("insured-list")


class InsuranceCreateView(CreateView):
    model = Insurance
    form_class = InsuranceForm
    template_name = "insurance/insurance_form.html"

    def form_valid(self, form):
        person = get_object_or_404(InsuredPerson, pk=self.kwargs["person_pk"])
        form.instance.insured_person = person
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("insured-detail", kwargs={"pk": self.kwargs["person_pk"]})

