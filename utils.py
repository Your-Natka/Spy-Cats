import requests

def validate_breed(breed_name: str) -> bool:
    """
    Перевіряє, чи існує порода кота через TheCatAPI
    """
    try:
        response = requests.get("https://api.thecatapi.com/v1/breeds")
        response.raise_for_status()
        breeds = [b["name"].lower() for b in response.json()]
        return breed_name.lower() in breeds
    except requests.RequestException:
        return False