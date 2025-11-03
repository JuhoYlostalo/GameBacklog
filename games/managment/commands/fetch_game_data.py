from django.core.management.base import BaseCommand
from dotenv import load_dotenv
import os
import requests

class Command(BaseCommand):
    
    help = "Fetches game data from RAWG api and inserts it into database"

    def add_arguments(self, parser):
        return super().add_arguments(parser)

    def handle(self, *args, **options):
        load_dotenv()
        API_KEY = os.getenv("RAWGAPIKEY")
        RAWG_URL = os.getenv("RAWGURL")

        print(API_KEY,RAWG_URL)