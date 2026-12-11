
from django.contrib import admin
from .models import Verse


@admin.register(Verse)
class VerseAdmin(admin.ModelAdmin):

    list_display = (
        'number',
        'section',
        'sequence',
    )

    list_filter = ('section',)

    search_fields = (
        'hindi',
        'english_meaning',
        'odia_meaning',
    )

    ordering = ('sequence',)

    fieldsets = (
        ('Verse Information', {
            'fields': (
                'section',
                'number',
                'sequence',
            )
        }),

        ('Translations', {
            'fields': (
                'hindi',
                'english_meaning',
                'odia_meaning',
            )
        }),

        ('Audio', {
            'fields': ('audio',)
        }),
    )
