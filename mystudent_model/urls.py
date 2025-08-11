from django.urls import path
from mystudent_model import views


urlpatterns = [
    path("getpost/", views.get_posts, name= "getpost"),
    path("createpost/", views.create_posts, name= "createpost"),
    path("updatepost/<int:student_id>/", views.update_posts, name= "updatepost"),
    path("deletepost/<int:student_id>/", views.delete_posts, name= "deletepost")
]