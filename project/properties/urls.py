from django.urls import path
from . import views

urlpatterns = [

    # client
    path('client/',views.client,name='client'),
    path('contact/',views.contact,name='contact'),
    path('properties/',views.view_properties.as_view(),name='properties'),
    path('properties_detail/<int:pk>/',views.view_properties_detail.as_view(),name='properties_detail'),
    path('properties_search/',views.PropertySearch.as_view(),name='properties_search'),
    # path('agents_profile/',views.agents_profile,name='agents_profile'),

    # agent 
    path('agent/',views.agent,name='agent'),
    path('view_property/',views.view_my_properties.as_view(),name='view_property'),
    path('my_properties_detail/<int:pk>/',views.view_my_properties_detail.as_view(),name='my_properties_detail'),
    path('delete_property/<int:pk>/',views.Delete_property.as_view(),name='delete_property'),
    path('add_property/',views.Add_property.as_view(),name='add_property'),
    path('update_property/<int:pk>/',views.Update_property.as_view(),name='update_property'),



]
