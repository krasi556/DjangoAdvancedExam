from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView, RedirectView, FormView

from core.forms import TotallyLegitForm
from employees.models import Employee


# Create your views here.

class LoadMainPageView(TemplateView):
    template_name = 'core/main-page.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        top_employee = Employee.objects.get_top_rated()
        context['employee'] = top_employee
        return context

class Custom500View(TemplateView):
    template_name = '500.html'
    
    def render_to_response(self, context, **response_kwargs):
        response_kwargs['status'] = 500
        return super().render_to_response(context, **response_kwargs)

class Custom404View(TemplateView):
    template_name = '404.html'

    def render_to_response(self, context, **response_kwargs):
        response_kwargs['status'] = 404
        return super().render_to_response(context, **response_kwargs)


class RedirectToMainPage(RedirectView):
    pattern_name = 'core:load-main-page'


class LoadAboutUsPage(TemplateView):
    template_name = 'core/about-us.html'


class ContactUs(FormView):
    template_name = 'core/contact-us.html'
    form_class = TotallyLegitForm
    success_url = reverse_lazy('core:load-main-page')
