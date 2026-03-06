from geopy.distance import geodesic
import folium

def task_func(dic):
    """
    Generates a Folium map with markers for specified locations and calculates the geodesic
    distances between each pair of locations.

    Parameters:
        dic (dict): A dictionary with location names as keys and their latitudes and longitudes
                    as values (e.g., {'Location': {'Lat': latitude, 'Lon': longitude}}).

    Returns:
        tuple: A tuple containing a Folium map object and a dictionary with pairs of location
               names as keys and their distances in kilometers as values.

    Raises:
        ValueError: If the input dictionary is empty.
    """
    if not dic:
        raise ValueError("The input dictionary is empty.")

    # Create a Folium map centered at the average latitude and longitude
    avg_lat = sum(location['Lat'] for location in dic.values()) / len(dic)
    avg_lon = sum(location['Lon'] for location in dic.values()) / len(dic)
    folium_map = folium.Map(location=[avg_lat, avg_lon], zoom_start=2)

    # Add markers for each location
    for name, coords in dic.items():
        folium.Marker(
            location=[coords['Lat'], coords['Lon']],
            popup=name
        ).add_to(folium_map)

    # Calculate geodesic distances between each pair of locations
    distances = {}
    locations = list(dic.keys())
    for i in range(len(locations)):
        for j in range(i + 1, len(locations)):
            loc1, loc2 = locations[i], locations[j]
            coords1 = (dic[loc1]['Lat'], dic[loc1]['Lon'])
            coords2 = (dic[loc2]['Lat'], dic[loc2]['Lon'])
            distance = geodesic(coords1, coords2).kilometers
            distances[(loc1, loc2)] = distance

    return folium_map, distances

# Example usage
result = task_func({'Place1': {'Lat': 0, 'Lon': 0}, 'Place2': {'Lat': 0, 'Lon': 1}})
print(isinstance(result, tuple) and len(result) == 2)  # True
print(isinstance(result[0], folium.folium.Map) and isinstance(result[1], dict))  # True