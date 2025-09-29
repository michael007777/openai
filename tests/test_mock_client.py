from comic_generator.api import MockImageAPIClient
from comic_generator.styles import AVAILABLE_STYLES


def test_mock_client_generates_requested_number_of_cards():
    client = MockImageAPIClient(image_size=128)
    style = AVAILABLE_STYLES[0]
    cards = client.generate_comic_cards(style=style, description="英雄", count=3)
    assert len(cards) == 3
    assert all(card.image_url.startswith("data:image") for card in cards)
