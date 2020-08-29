from django.shortcuts import render, HttpResponse


def home_page_view(request):
    return HttpResponse('Hello World!')
