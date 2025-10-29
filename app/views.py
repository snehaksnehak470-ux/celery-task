from django.shortcuts import render
from django.http import JsonResponse
from .tasks import add

# Create your views here.

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@csrf_exempt
def add_view(request):
    result = add(4, 6)
    return JsonResponse({"task": result, "status": "Task submitted"})
