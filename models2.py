from django.contrib import admin
from django.contrib.auth.models import User
from django.db import models


class Game(models.Model):
    user = models.ForeignKey(
	    User, on_delete=models.CASCADE, related_name="games", verbose_name="Користувач"
	)
    created_at = models.DateTimeField("Дата створення", auto_now_add=True)

    class Meta:
        verbose_name = "Гра"
        verbose_name_plural = "Ігри"



    def __str__(self):
        return f"Game #{self.pk} for {self.user.username}"

    @property
    @admin.display(description='Кількість запитань')
    def questions_count(self):
        return self.questions.count()


class Question(models.Model):
    game = models.ForeignKey(
        Game, on_delete=models.CASCADE, related_name="questions", verbose_name="Гра"


    )
    text = models.CharField("Запитання", max_length=200)
    answer = models.CharField("Відповідь", max_length=100)
    created_at = models.DateTimeField("Дата запитання", auto_now_add=True)


    class Meta:
        verbose_name = "Запитання"
        verbose_name_plural = "Запитання"


    def __str__(self):
        return self.text	