from unittest.mock import patch
from catalog.apps import CatalogConfig
from catalog.views import contacts, home

app_name = CatalogConfig.name

urlpatterns = [
    patch('', home, name='home'),
    patch('contacts', contacts, name='contscts')
]