from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, HttpResponseRedirect
from .models import Question, Choice, Sondage
from django.db.models import F
from django.urls import reverse
from django.views import generic



# Chaque vue générique doit connaître le modèle sur lequel elle agira.
# Pour cela, on utilise soit l’attribut model (dans cet exemple, model = Question pour DetailView et ResultsView),
# soit on définit la méthode get_queryset() (tel qu’illustré pour la vue IndexView).

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-pub_date")[:5]

class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"


class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1                          # demande à la base de données d’augmenter le nombre de votes de 1.
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))

def liste_sondages(request):
    sondages = [
        {"id": 1, "titre": "Sondage Satisfaction Clients"},
        {"id": 2, "titre": "Sondage Évaluation Produit"},
    ]
    return render(request, "polls/liste.html", {"sondages": sondages})

def afficher_question(request, sondage_id):
    question = "Quel est votre niveau de satisfaction ?"
    return render(request, "polls/question.html", {
        "question": question,
        "sondage_id": sondage_id
    })

def detail_sondage(request, sondage_id):
    sondage = get_object_or_404(Sondage, pk=sondage_id)
    questions = sondage.question_set.all()  # Récupère toutes les questions liées à ce sondage
    return render(request, 'polls/detail_sondage.html', {
        'sondage': sondage,
        'questions': questions
    })

def accueil(request):
    return render(request, "polls/accueil.html")