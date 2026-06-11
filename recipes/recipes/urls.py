from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from calculator import views

def home(request):
    return HttpResponse(
        "Добро пожаловать Доступные рецепты:<br>"
        "• <a href='/omlet/'>Омлет</a><br>"
        "• <a href='/pasta/'>Паста</a><br>"
        "• <a href='/buter/'>Бутерброд</a>"
    )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('<str:recipe>/', views.index),
]