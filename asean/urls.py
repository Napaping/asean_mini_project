from django.urls import path
from . import views

urlpatterns=[
    path('Home',views.index),
    path('Thailand',views.th),
    path('Cambodia',views.cam),
    path('Brunei',views.bru),
    path('Indonesia',views.indo),
    path('Laos',views.lao),
    path('Malaysia',views.mala),
    path('Myanmar',views.myan),
    path('Philippines',views.phil),
    path('Singapore',views.sing),
    path('Vietnam',views.viet),
]