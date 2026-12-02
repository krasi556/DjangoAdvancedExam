from django.urls import path, include

from reviews import views

app_name = 'reviews'

urlpatterns = [

    path('show-employees-reviews/', views.show_employees_for_review, name='show-employees-reviews'),

    path('employee-reviews-<int:employee_id>/', include([
        path('', views.CurrentEmployeeReviews.as_view(), name='current-employee-reviews'),
        path('create/', views.LeaveReview.as_view(), name='leave-review'),
    ])),
    path('review-<int:review_id>/', include([
        path('edit/', views.EditReviewView.as_view(), name='edit-review'),
        path('delete/', views.DeleteReviewView.as_view(), name='delete-review')
    ]))

]
