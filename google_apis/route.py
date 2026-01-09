import requests
from config.settings import GOOGLE_MAP_API_KEY

def get_all_routes(start_coords, end_coords, mode=None):
    """
    Gets all possible routes between two coordinates using Google Maps Directions API.

    Args:
        start_coords (tuple): (latitude, longitude) of the starting point
        end_coords (tuple): (latitude, longitude) of the destination
        mode (str, optional): 'driving', 'walking', 'bicycling', 'transit'. Defaults to 'driving'.

    Returns:
        List of dicts with distance, duration, and route overview polyline.
    """
    if not mode:
        mode = "driving"

    url = "https://maps.googleapis.com/maps/api/directions/json"
    params = {
        "origin": f"{start_coords[0]},{start_coords[1]}",
        "destination": f"{end_coords[0]},{end_coords[1]}",
        "mode": mode,
        "alternatives": "true",  # request multiple routes
        "key": GOOGLE_MAP_API_KEY
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        if data["status"] != "OK":
            raise Exception(f"API Error: {data['status']} - {data.get('error_message', '')}")

        return [
            {
                "distance_km": leg["distance"]["value"] / 1000,
                "duration_min": leg["duration"]["value"] / 60,
                "overview_polyline": route["overview_polyline"]["points"]
            }
            for route in data["routes"]
            for leg in route["legs"]
        ]
    else:
        raise Exception(f"HTTP Error: {response.status_code} - {response.text}")
