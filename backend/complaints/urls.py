from django.urls import path
from . import views
urlpatterns=[
    path('create/',views.CreateComplaint),
    path('resolve/<int:id>/', views.resolve_complaint),
    path('list/',views.list_complaint),
    path('pending/',views.pending_complaints)
]