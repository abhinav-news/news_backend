from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.timezone import now

from newsApp.models import Article


class Command(BaseCommand):
    help = 'Publishes articles whose scheduled_at time has passed'

    def handle(self, *args, **options):
        with transaction.atomic():
            articles = list(
                Article.objects.select_for_update().filter(
                    is_published=False,
                    scheduled_at__isnull=False,
                    scheduled_at__lte=now(),
                )
            )

            for article in articles:
                article.is_published = True
                article.save(update_fields=['is_published', 'published_at', 'updated_at'])

        self.stdout.write(
            self.style.SUCCESS(f'Published {len(articles)} scheduled article(s)')
        )
