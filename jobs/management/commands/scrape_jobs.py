from django.core.management.base import BaseCommand
from jobs.models import Job
import requests
from bs4 import BeautifulSoup


class Command(BaseCommand):
    help = 'Scrapes job listings from a website and saves them to the database'

    def handle(self, *args, **kwargs):
        url = 'https://realpython.github.io/fake-jobs/'
        response = requests.get(url)
        soup = BeautifulSoup(response.text, 'html.parser')
        jobs =  soup.find_all('div', class_='card-content')

        for job in jobs:
            title = job.find('h2').text.strip()
            company = job.find('h3').text.strip()
            location = job.find('p', class_='location').text.strip()

            Job.objects.get_or_create(
                title=title,
                company=company,
                location=location,
                defaults={
                    'description' : 'No description provided',
                    'apply_link' : 'https://realpython.github.io/fake-jobs/'
                }
            )
            self.stdout.write(self.style.SUCCESS("Jobs saved successfully!"))