from django.db import models

class Movie(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="映画タイトル"
    )
    genre = models.CharField(
        max_length=200,
        verbose_name="ジャンル"
    )
    language = models.CharField(
        max_length=200,
        verbose_name="言語"
    )
    user_score = models.PositiveIntegerField(
        verbose_name="評価スコア"
    )
    runtime = models.PositiveIntegerField(
        verbose_name="上映時間"
    )
    release_date = models.DateField(
        verbose_name="公開年月",
    )
    year = models.PositiveIntegerField(
        verbose_name="公開年"
    )
    year_num = models.CharField(
        max_length=200,
        verbose_name="年号"
    )
    director = models.CharField(
        max_length=255,
        verbose_name="製作者",
        null=True, 
        blank=True
    )
    budget = models.PositiveIntegerField(
        verbose_name="製作費",
        null=True, 
        blank=True
    )
    revenue = models.PositiveIntegerField(
        verbose_name="収益",
        null=True, 
        blank=True
    )
    front_poster = models.CharField(
        max_length=1000,
        verbose_name="表紙ポスター",
    )
    back_poster = models.CharField(
        max_length=1000,
        verbose_name="背面ポスター",
    )

    def __str__(self):
        return self.title