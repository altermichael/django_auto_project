from django.views.generic import ListView, DetailView, DeleteView, CreateView, UpdateView
from .models import Car, CarDetail
from django.urls import reverse, reverse_lazy
from .forms import CarForm, CarDetailForm
from django.shortcuts import get_object_or_404


class CarListView(ListView):
    model = Car

class CarDetailView(DetailView):
    model = Car

class CarCreateView(CreateView):
    model = Car
    form_class = CarForm
    template_name = 'showroom/car_form.html'

    def get_success_url(self):
        return reverse('car_detail_create', kwargs={'pk': self.object.pk})
    
class CarDetailCreateView(CreateView):
    model = CarDetail
    form_class = CarDetailForm
    template_name = 'showroom/car_detail_form.html'

    def form_valid(self, form):
        car_id = self.kwargs['pk']
        form.instance.car_id = car_id
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse('car_detail', kwargs={'pk': self.kwargs['pk']})

class CarDeleteView(DeleteView):
    model = Car
    template_name = 'showroom/car_confirm_delete.html'
    success_url = reverse_lazy('car_list')

class CarUpdateView(UpdateView):
    model = Car
    form_class = CarForm
    template_name = 'showroom/car_form.html'
    
    def get_success_url(self):
        return reverse('car_detail_update', kwargs={'pk': self.object.pk})

class CarDetailUpdateView(UpdateView):
    model = CarDetail
    form_class = CarDetailForm
    template_name = 'showroom/car_detail_form.html'

    def get_object(self, queryset=None):
        car_id = self.kwargs['pk']
        return get_object_or_404(CarDetail, car_id=car_id)
    
    def get_success_url(self):
        return reverse('car_detail', kwargs={'pk': self.kwargs['pk']})
    
