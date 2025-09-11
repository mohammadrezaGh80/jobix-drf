from django.core.management.base import BaseCommand
from django.db import transaction

import requests

from locations.models import Province, City


class Command(BaseCommand):
    help = 'Load Iranian provinces and cities from API into database'

    @transaction.atomic
    def handle(self, *args, **options):
        self.load_provinces()

        self.load_cities()

        self.stdout.write(
            self.style.SUCCESS('Successfully loaded Iranian locations from API!')
        )

    def load_provinces(self):
        self.stdout.write(self.style.HTTP_INFO('Loading provinces from API...'))
        
        try:
            response = requests.get('https://iran-locations-api.ir/api/v1/fa/states')
            response.raise_for_status()
            
            provinces_data = response.json()
            
            all_provinces = []
            for province_data in provinces_data:
                all_provinces.append(Province(name=province_data['name']))
            
            if all_provinces:
                self.stdout.write(f'Creating {len(all_provinces)} provinces in database...')
                Province.objects.bulk_create(all_provinces, ignore_conflicts=True)
                self.stdout.write(self.style.SUCCESS(f'Successfully created {len(all_provinces)} provinces.\n'))
            else:
                self.stdout.write(self.style.WARNING('No provinces to create.\n'))
            
        except requests.exceptions.RequestException as e:
            self.stdout.write(
                self.style.ERROR(f'Error loading provinces from API: {e}')
            )
            raise

    def load_cities(self):
        self.stdout.write(self.style.HTTP_INFO('Loading cities from API...'))
        
        provinces = Province.objects.all()
        all_cities = []
        
        for province in provinces:
            try:
                response = requests.get(
                    f'https://iran-locations-api.ir/api/v1/fa/cities?state={province.name}'
                )
                response.raise_for_status()

                cities_data = response.json()[0]['cities']
                for city_data in cities_data:
                    all_cities.append(City(
                        name=city_data['name'],
                        province=province
                    ))        
            except requests.exceptions.RequestException as e:
                self.stdout.write(
                    self.style.WARNING(f'Error loading cities for {province.name}: {e}')
                )
                continue
        
        if all_cities:
            self.stdout.write(f'Creating {len(all_cities)} cities in database...')
            City.objects.bulk_create(all_cities, ignore_conflicts=True)
            self.stdout.write(self.style.SUCCESS(f'Successfully created {len(all_cities)} cities.\n'))
        else:
            self.stdout.write(self.style.WARNING('No cities to create.\n'))
