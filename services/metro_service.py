# services/metro_service.py

from geopy.distance import great_circle

metro_stations = {
    "Ameerpet Metro": (17.435723391979465, 78.44458510250297, "ameerpetmetro"),
    "Secunderabad East Metro": (17.435941421622882, 78.50542839511284, "secondrabadmetro"),
    "MG Bus Station Metro": (17.378494099997923, 78.48570319141346, "mgbsmetro")
}

def find_closest_station(lat, lon):
    closest_station = None
    min_distance = float('inf')
    for station, (station_lat, station_lon, db_name) in metro_stations.items():
        distance = great_circle((lat, lon), (station_lat, station_lon)).meters
        if distance < min_distance:
            min_distance = distance
            closest_station = (station, db_name)
    return closest_station

def calculate_walking_distance_osmnx(orig_lat, orig_lon, dest_lat, dest_lon):
    import osmnx as ox
    import networkx as nx

    # Create a graph around the origin point
    G = ox.graph_from_point((orig_lat, orig_lon), dist=1000, network_type='walk')
    orig_node = ox.distance.nearest_nodes(G, X=orig_lon, Y=orig_lat)
    dest_node = ox.distance.nearest_nodes(G, X=dest_lon, Y=dest_lat)

    # Calculate the shortest path length
    try:
        route_length = nx.shortest_path_length(G, orig_node, dest_node, weight='length')
        return route_length
    except nx.NetworkXNoPath:
        # If no path exists, fallback to great-circle distance
        return great_circle((orig_lat, orig_lon), (dest_lat, dest_lon)).meters