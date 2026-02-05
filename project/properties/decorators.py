from django.shortcuts import redirect
from functools import wraps
from django.contrib.auth.mixins import AccessMixin


class AgentOnly(AccessMixin):

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != 'agent':
            return redirect('login')
        
        return super().dispatch(request, *args, **kwargs)
    
class ClientOnly(AccessMixin):

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return self.handle_no_permission()
        
        if request.user.role != 'client':
            return redirect('login')
        
        return super().dispatch(request, *args, **kwargs)
    



def agent_only(view_func):

    @wraps(view_func)
    def _wrapped_view(request,*args, **kwargs):

        if request.user.is_authenticated and request.user.role == 'agent':

            return view_func(request,*args, **kwargs)
        
        elif  request.user.is_authenticated and request.user.role == 'client':

            return redirect('client')
        
        else:

            return redirect('login')
        
    return _wrapped_view



def client_only(view_func):

    @wraps(view_func)
    def _wrapped_view(request,*args, **kwargs):

        if request.user.is_authenticated and request.user.role == 'client':

            return view_func(request,*args, **kwargs)
        
        elif  request.user.is_authenticated and request.user.role == 'agent':

            return redirect('agent')
        
        else:

            return redirect('login')
        
    return _wrapped_view