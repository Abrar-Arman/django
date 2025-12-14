from django.urls import path

from .views import test,sync_view

urlpatterns = [
    path('async-test/', test),
    path("sync-test/", sync_view),

]