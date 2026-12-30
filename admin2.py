from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
from django.contrib import admin
from django.contrib.auth.models import Group

from .models import Game, Question


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 0


class GameAdmin(admin.ModelAdmin):
    list_display = ("user", "questions_count", "created_at")
    list_filter = ("user",)
    search_fields = ("user__username",)
    inlines = [QuestionInline]
    date_hierarchy = "created_at"


admin.site.register(Game, GameAdmin)

admin.site.unregister(Group)
