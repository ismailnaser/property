from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy
from . import decorators
from django.views import generic
from django.contrib.auth.mixins import LoginRequiredMixin
from . import models
from django.utils.decorators import method_decorator
from . import forms
from . import filters



# Create your views here.

# client views 

@login_required
@decorators.client_only
def client(request):

    prop_filter = filters.PropertiesFilters()


    return render(request,'properties/index.html',{'filter':prop_filter})




@login_required
@decorators.client_only
def contact(request):


    return render(request,'properties/contact.html')





class view_properties(decorators.ClientOnly,generic.ListView):
    model = models.Properties
    template_name = 'properties/properties.html'
    context_object_name = 'properties'

    def get_queryset(self):
        return models.Properties.objects.all()
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = filters.PropertiesFilters()
        return context






class view_properties_detail(decorators.ClientOnly,generic.DetailView):
    model = models.Properties
    template_name = 'properties/property-details.html'
    context_object_name = 'properties'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('images')




class PropertySearch(decorators.ClientOnly,generic.ListView):

    model=models.Properties
    template_name='properties/properties_search.html'
    context_object_name = 'properties'
    # paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        self.filterset = filters.PropertiesFilters(self.request.GET,queryset=queryset)
        return self.filterset.qs
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filter'] = self.filterset
        return context
    
    


























# agent views

@login_required
@decorators.agent_only
def agent(request):


    return render(request,'agent/home_page_agent.html')

















class view_my_properties(decorators.AgentOnly,generic.ListView):
    model = models.Properties
    template_name = 'agent/view_properties.html'
    context_object_name = 'properties'

    def get_queryset(self):
        return models.Properties.objects.filter(agent=self.request.user)
    

class view_my_properties_detail(decorators.AgentOnly,generic.DetailView):
    model = models.Properties
    template_name = 'agent/property-details.html'
    context_object_name = 'properties'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('images')
    

class Delete_property(decorators.AgentOnly,generic.DeleteView):

    model=models.Properties
    success_url=reverse_lazy('view_property')

class Update_property(decorators.AgentOnly,generic.UpdateView):

    model=models.Properties
    # form_class=forms.UpdateBlog
    template_name='agent/update_properties.html'
    success_url=reverse_lazy('view_property')


class Add_property(decorators.AgentOnly,generic.CreateView):
    model=models.Properties
    form_class=forms.AddPropertyForm
    success_url=reverse_lazy('view_property')
    template_name='agent/add_property.html'

    def form_valid(self, form):
        form.instance.agent=self.request.user
        self.object=form.save()
        return super().form_valid(form)

    

class Update_property(decorators.AgentOnly,generic.UpdateView):

    model=models.Properties
    form_class=forms.UpdatePropertyForm
    template_name='agent/update_properties.html'
    success_url=reverse_lazy('view_property')






@login_required
@decorators.agent_only
def profile_pic(request):

    user=request.user 

    if request.method=='POST':

        if 'profile_pic' in request.FILES:

            user.profile_pic=request.FILES['profile_pic']
            user.save()
            return redirect('profile',pk=user.id)
        
    return render(request,'agent/profile.html',{'user':user})


@login_required
@decorators.agent_only
def delete_profile_pic(request):

    user=request.user
    if request.method == 'POST':


        user.profile_pic.delete(save=False)
        user.profile_pic=None
        user.save()

    return redirect('profile',pk=user.id)



class Update_Information(decorators.AgentOnly,generic.UpdateView):

    model=models.CustomUser
    form_class=forms.UpdateInformation
    template_name='agent/edit_information.html'

    
    def get_object(self):
        return self.request.user
    
    def form_valid(self, form):
        form.save(commit=True)
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('profile',kwargs={'pk':self.request.user.id})
    