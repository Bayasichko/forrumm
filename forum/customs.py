from django.shortcuts import redirect
from django.urls import reverse

def custom_staff_required(view_func):
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_staff:
            current_url = request.path_info
            return redirect(f"{reverse('staff_required_message')}?next={current_url}")
        return view_func(request, *args, **kwargs)
    return _wrapped_view