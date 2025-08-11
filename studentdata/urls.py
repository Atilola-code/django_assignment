from django.urls import path
from studentdata import views

urlpatterns = [
    path("getpost/", views.get_posts),
    path("createpost/", views.create_posts),
    path("updatepost/<int:id>/", views.update_posts),
    path("deletepost/<int:id>/", views.delete_posts)
]