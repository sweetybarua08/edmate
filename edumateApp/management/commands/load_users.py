import json
from django.core.management.base import BaseCommand
from edumateApp.models import User

class Command(BaseCommand):
    help = 'Loads users from users.json into the database'

    def handle(self, *args, **options):
        with open('edumateApp/users.json') as f:
            users = json.load(f)

        for user_data in users:
            User.objects.create(
                id=user_data['id'],
                name=user_data['name'],
                skills_have=user_data['skills_have'],
                skills_want=user_data['skills_want'],
                goals=user_data['goals'],
                availability=user_data['availability'],
                style=user_data['style']
            )
        self.stdout.write(self.style.SUCCESS('Successfully loaded users'))
