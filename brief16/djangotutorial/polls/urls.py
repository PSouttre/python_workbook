from django.urls import path
from . import views

app_name = "polls"

urlpatterns = [
    path("accueil/", views.accueil, name="accueil"),
    path("", views.accueil, name="index"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/results/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/vote/", views.vote, name="vote"),
    path("liste/", views.liste_sondages, name='liste_sondages'),
    path('<int:sondage_id>/', views.detail_sondage, name='detail_sondage'),

]