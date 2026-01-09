from google_apis.route import get_all_routes


start = (37.7749, -122.4194)  # San Francisco
end = (37.3382, -121.8863)    # San Jose

routes = get_all_routes(start, end, mode="driving")
for i, r in enumerate(routes):
    print(f"Route {i+1}: {r['distance_km']:.2f} km, {r['duration_min']:.2f} min")
