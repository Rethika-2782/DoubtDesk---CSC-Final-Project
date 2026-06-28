from django.urls import path
from . import views

urlpatterns = [
    path('',                                    views.doubt_list,    name='doubt_list'),
    path('raise/',                              views.doubt_create,  name='doubt_create'),
    path('<int:pk>/',                           views.doubt_detail,  name='doubt_detail'),
    path('<int:pk>/edit/',                      views.doubt_edit,    name='doubt_edit'),
    path('<int:pk>/delete/',                    views.doubt_delete,  name='doubt_delete'),
    path('<int:pk>/answer/<int:answer_pk>/accept/', views.accept_answer, name='accept_answer'),
    path('<int:pk>/answer/<int:answer_pk>/delete/', views.delete_answer, name='delete_answer'),
]
