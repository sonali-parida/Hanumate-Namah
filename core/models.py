
from django.db import models


class Verse(models.Model):

    SECTION_CHOICES = [
        ('DOHA', 'Doha'),
        ('CHAUPAI', 'Chaupai'),
    ]

    section = models.CharField(
        max_length=10,
        choices=SECTION_CHOICES
    )

    number = models.PositiveSmallIntegerField()

    sequence = models.PositiveSmallIntegerField(unique=True)

    hindi = models.TextField()

    english_meaning = models.TextField()

    odia_meaning = models.TextField(
        blank=True,
        help_text="Odia translation of this verse."
    )

    audio = models.FileField(
        upload_to='verses/audio/',
        blank=True,
        null=True
    )

    class Meta:
        ordering = ['sequence']

        constraints = [
            models.UniqueConstraint(
                fields=['section', 'number'],
                name='unique_verse_number_per_section'
            )
        ]

    def __str__(self):
        return f"{self.get_section_display()} - {self.number}"
