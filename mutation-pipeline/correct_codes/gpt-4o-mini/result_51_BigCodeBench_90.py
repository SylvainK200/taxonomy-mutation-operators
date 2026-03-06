import numpy as np
import pandas as pd
import math

def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great-circle distance between two points on the Earth's surface.
    """
    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Radius of Earth in kilometers
    r = 6371
    return c * r

def task_func(data, target, k):
    """
    Calculate the 'k' nearest neighbors by geographic coordinates using a dataset 
    and a target data point. The function returns a list of the 'k' nearest neighbors, 
    sorted in ascending order of their distances from the target.
    """
    if not isinstance(k, int) or k < 0:
        raise ValueError("k must be a non-negative integer.")
    
    # Extract target latitude and longitude
    target_lat, target_lon = target
    
    # Calculate distances from the target to each point in the dataset
    distances = []
    for index, row in data.iterrows():
        lat, lon = row['Latitude'], row['Longitude']
        distance = haversine_distance(target_lat, target_lon, lat, lon)
        distances.append((distance, [lat, lon]))
    
    # Sort the distances and get the 'k' nearest neighbors
    distances.sort(key=lambda x: x[0])
    nearest_neighbors = [location for _, location in distances[:k]]
    
    return nearest_neighbors

# Example usage
data = pd.DataFrame([[14, 25], [1, 22], [7, 8]], columns=['Latitude', 'Longitude'])
target = [10, 15]
k = 2
print(task_func(data, target, k))