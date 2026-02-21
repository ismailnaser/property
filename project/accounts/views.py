from django.shortcuts import render
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.urls import reverse, reverse_lazy
from . import models
from . import forms
from django.shortcuts import redirect
from properties import decorators


class Register(generic.CreateView):

    model=models.CustomUser
    form_class=forms.CustomRegister
    success_url=reverse_lazy('login')
    template_name='register/register.html'

    def get_success_url(self):
        return reverse('login')
    
    def form_valid(self, form):
        user=form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        return super().form_valid(form)
    



@login_required
def login_filter(request):

    if request.user.role == 'agent':

        return redirect('agent')
    
    else: 
        return redirect('client')
    


class Profile(decorators.AgentOnly,generic.DetailView):

    model = models.CustomUser
    template_name = 'agent/profile.html'
    context_object_name = 'user'

