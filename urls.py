from django.http import HttpResponse, JsonResponse
from django.urls import path


def home(_request):
    return HttpResponse("Hello from Django on SakooCloud!\n")


def health(_request):
    return JsonResponse({"status": "ok"})


urlpatterns = [path("", home), path("healthz", health)]
