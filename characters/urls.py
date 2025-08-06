from django.urls import path
from drf_spectacular.views import SpectacularSwaggerView, SpectacularAPIView

from characters.views import get_random_character_view, CharacterListView

app_name = "characters"
urlpatterns = [
    path("characters/", CharacterListView.as_view(), name="character-list"),
    path("characters/random", get_random_character_view, name="character-random"),
]
