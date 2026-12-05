from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db.models import Avg
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.views.generic import ListView, CreateView, TemplateView, UpdateView, DeleteView
from rest_framework.exceptions import PermissionDenied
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


# def change_employee_permission(permission):
#     def decorator(edit_review):
#         def wrapp(request, review_id):
#             if not request.user.has_perm(permission):
#                 messages.error(request, 'You got no permission')
#                 return redirect('core:redirect-home')
#             return edit_review(request, review_id)
#
#         return wrapp
#
#     return decorator


class EditReviewView(UpdateView):
    model = Review
    form_class = EditReview
    template_name = 'reviews/edit-review.html'
    pk_url_kwarg = 'review_id'
    success_url = reverse_lazy('core:redirect-home')

    def dispatch(self, request, *args, **kwargs):
        review = get_object_or_404(Review, pk=self.kwargs['review_id'])
        if review.author != self.request.user:
            messages.error(self.request, 'You got no permission')
            return redirect('core:redirect-home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['employee'] = self.object.employee
        context['review'] = self.object
        return context


class DeleteReviewView(DeleteView):
    model = Review
    form_class = DeleteReview
    template_name = 'reviews/delete-review.html'
    pk_url_kwarg = 'review_id'

    def get_success_url(self):
        return reverse(
            'reviews:current-employee-reviews', kwargs={'employee_id': self.object.employee_id}
        )

    def dispatch(self, request, *args, **kwargs):
        review = get_object_or_404(Review, pk=self.kwargs['review_id'])
        if review.author != self.request.user:
            messages.error(self.request, 'You got no permission')
            return redirect('core:redirect-home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['employee'] = self.object.employee
        context['review'] = self.object
        return context
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['instance'] = self.object
        return kwargs

# def delete_review(request, review_id):
#     user = request.user
#     review_author = Review.objects.get(pk=review_id)
#     if not user == review_author.author:
#         messages.error(request, 'You got no permission')
#         return redirect('core:redirect-home')
#
#     review = get_object_or_404(Review, id=review_id)
#     form = DeleteReview(request.POST or None, instance=review)
#
#     if request.method == 'POST' and form.is_valid():
#         review.delete()
#         return redirect('reviews:current-employee-reviews', review.employee_id)
#     context = {
#         'form': form,
#         'review': review,
#         'employee': review.employee,
#     }
#     return render(request, 'reviews/delete-review.html', context)
