from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.core.paginator import Paginator
from django.db.models import Avg
from django.shortcuts import render, get_object_or_404
from django.urls import reverse
from django.views.generic import ListView, CreateView, TemplateView, UpdateView, DeleteView
from rest_framework.reverse import reverse_lazy

from employees.models import Employee
from reviews.forms import ReviewForms, CreateReview, EditReview, DeleteReview
from reviews.models import Review

# Create your views here.

UserModel = get_user_model()


def show_employees_for_review(request):
    all_employees = Employee.objects.all().order_by('id')
    form = ReviewForms()
    paginator = Paginator(all_employees, 1)
    page = request.GET.get('page')
    page_obj = paginator.get_page(page)
    context = {
        'employees': page_obj,
        'form': form
    }
    return render(request, 'reviews/review-employees.html', context)


class LeaveReview(LoginRequiredMixin, CreateView):
    template_name = 'reviews/review-details.html'
    model = Review
    form_class = CreateReview

    def get_success_url(self):
        return reverse(
            'employees:focused-employee', kwargs={'pk': self.get_employee().id}
        )

    def get_employee(self):
        return get_object_or_404(Employee, pk=self.kwargs['employee_id'])

    def form_valid(self, form):
        form.instance.employee = self.get_employee()
        form.instance.author = self.request.user
        return super().form_valid(form)


class CurrentEmployeeReviews(TemplateView):
    template_name = 'reviews/show-reviews-for-current-employee.html'

    def get_employee(self, employee_id):
        return get_object_or_404(
            Employee.objects
            .annotate(avg_rating=Avg('reviews__rating'))
            .prefetch_related('reviews'),
            id=employee_id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        employee = self.get_employee(kwargs['employee_id'])
        context['avg_rating'] = f"{employee.avg_rating or 0:.2f}"
        context['reviews'] = employee.reviews.all()
        context['employee'] = employee
        return context

class EditReviewView(UserPassesTestMixin, UpdateView):
    model = Review
    form_class = EditReview
    template_name = 'reviews/edit-review.html'
    pk_url_kwarg = 'review_id'
    success_url = reverse_lazy('core:redirect-home')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['employee'] = self.object.employee
        context['review'] = self.object
        return context

    def test_func(self):
        return (self.get_object().author == self.request.user
                or self.request.user.has_perm('reviews.can_edit_reviews'))


class DeleteReviewView(UserPassesTestMixin, DeleteView):
    model = Review
    form_class = DeleteReview
    template_name = 'reviews/delete-review.html'
    pk_url_kwarg = 'review_id'

    def get_success_url(self):
        return reverse(
            'reviews:current-employee-reviews', kwargs={'employee_id': self.object.employee_id}
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['employee'] = self.object.employee
        context['review'] = self.object
        return context
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance'] = self.object
        return kwargs

    def test_func(self):
        return (self.get_object().author == self.request.user
                or self.request.user.has_perm('reviews.can_edit_reviews'))
