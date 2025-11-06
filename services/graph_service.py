# services/graph_service.py

import networkx as nx
import osmnx as ox
from geopy.distance import great_circle
from geopy.distance import geodesic
from math import radians, cos, sin, asin, sqrt
import ast
import json
from datetime import datetime

def build_graph(start_nodes, end_nodes, edges):
    G = nx.Graph()
    for row in start_nodes + end_nodes:
        node_id, lat1, lon1, lat2, lon2 = row
        G.add_node(node_id, pos=((lat1, lon1), (lat2, lon2)))
    for start_node, end_node, distance, rating, crime_index, shop_data in edges:
        G.add_edge(start_node, end_node, weight=distance, rating=rating, crime_index=crime_index, shop_data=shop_data)
    return G

def haversine(lat1, lon1, lat2, lon2):
    """
    Calculates the Haversine distance between two points on Earth.
    """
    R = 6371000  # Radius of Earth in meters
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return R * c


def find_nearest_node_origin(origin_lat, origin_lon, destination_lat, destination_lon, reference_lat, reference_lon, nodes):
    """
    Finds the nearest node based on the origin, destination, and reference point.
    """
    distance_to_reference = haversine(origin_lat, origin_lon, reference_lat, reference_lon)
    print(f"Distance to reference: {distance_to_reference} meters")

    if distance_to_reference > 300:
        print("Reference point is more than 200m away. Returning original coordinates.")
        return (origin_lat, origin_lon)

    min_distance = float('inf')
    nearest_node = None

    for node_id, node_lat, node_lon in nodes:
        distance = haversine(destination_lat, destination_lon, float(node_lat), float(node_lon))
        print(f"Distance to node {node_id}: {distance} meters")

        if distance < min_distance:
            min_distance = distance
            nearest_node = (float(node_lat), float(node_lon))
            print(f"New nearest node: {nearest_node} with distance {min_distance}")

    print(f"Final nearest node: {nearest_node}")
    return nearest_node

def are_paths_similar_with_shortest_path(total_distance, total_rating):
    # Conditions for paths being similar
    if total_distance < 100 :
        print("Paths are similar _with_shortest path(Condition 1 satisfied).")
        return True
    elif total_distance < 120 :
        print("Paths are similar Paths are similar _with_shortest path(Condition 2 satisfied).")
        return True
   
   
    # Explicit conditions for paths not being similar
    if total_distance >= 120 :
        print("Paths are not similar: Paths are similar _with_shortest path")
        return False

def is_similar_path_with_shortest_path(path1, path2, distance_threshold=60, rating_threshold=1.0):
    """
    Check if two paths are similar based on:
    1. The total distance of differing edges (must be less than `distance_threshold` meters).
    2. The total rating of differing edges (must be less than `rating_threshold`).

    Parameters:
        path1 (dict): First path with 'edges' as a list of dictionaries.
        path2 (dict): Second path with 'edges' as a list of dictionaries.
        distance_threshold (float): Maximum allowed total distance of differing edges (in meters).
        rating_threshold (float): Maximum allowed total rating of differing edges.

    Returns:
        bool: True if both conditions are met, False otherwise.
    """
    # Extract the edges from both paths
    edges1 = path1['edges']
    edges2 = path2['edges']

    # Convert edges to sets of tuples for comparison
    set_edges1 = {(edge['start_node']['latitude'], edge['start_node']['longitude'],
                   edge['end_node']['latitude'], edge['end_node']['longitude']) for edge in edges1}
    set_edges2 = {(edge['start_node']['latitude'], edge['start_node']['longitude'],
                   edge['end_node']['latitude'], edge['end_node']['longitude']) for edge in edges2}

    # Find the symmetric difference (edges present in one path but not the other)
    edge_difference = set_edges1.symmetric_difference(set_edges2)

    # print(f"Path 1 Edges: {set_edges1}")
    # print(f"Path 2 Edges: {set_edges2}")
    # print(f"Differing Edges: {edge_difference}")
    # print(f"Number of Differing Edges: {len(edge_difference)}")

    # Calculate the total distance and total rating of the differing edges
    total_distance = 0
    weighted_rating_sum = 0
    total_rating = 0

    print("\n--- Calculating Distance and Rating for Each Differing Edge ---")
    for edge in edge_difference:
        # Find the corresponding edge in the original paths to get its length and rating
        for path in [path1, path2]:
            for e in path['edges']:
                if ((e['start_node']['latitude'], e['start_node']['longitude'],
                     e['end_node']['latitude'], e['end_node']['longitude']) == edge or
                    (e['end_node']['latitude'], e['end_node']['longitude'],
                     e['start_node']['latitude'], e['start_node']['longitude']) == edge):
                    # Calculate distance using great_circle
                    coord1 = (e['start_node']['latitude'], e['start_node']['longitude'])
                    coord2 = (e['end_node']['latitude'], e['end_node']['longitude'])
                    edge_length = great_circle(coord1, coord2).meters
                    total_distance += e['length_meters']
                    weighted_rating_sum += e['rating'] * edge_length
                    print("this is the Total Rating of Differing Edges:",weighted_rating_sum)
                    # total_length += edge_length
                    break

                    # Add the rating of the edge
                    # total_rating += e['rating']

                    # Print details for this edge
                    print(f"Edge {edge}:")
                    print(f"  - Start Node: {coord1}")
                    print(f"  - End Node: {coord2}")
                    print(f"  - Distance: {edge_length:.2f} meters")
                    print(f"  - Rating: {e['rating']:.2f}")
                    print(f"  - Cumulative Total Distance: {total_distance:.2f} meters")
                    print(f"  - Cumulative Total Rating: {total_rating:.2f}\n")
                    break

    # Print summary of calculations
    print("--- Final Summary ---")
    # print(f"Total Distance of Differing Edges: {total_distance:.2f} meters")
    # print(f"Total Rating of Differing Edges: {total_rating:.2f}")

    # Compute weighted average rating
    total_rating = (weighted_rating_sum / total_distance) if total_distance > 0 else 0
    print(f"this is the total_rating_of each path{total_rating:.2f} where total distance{total_distance:.2f}")

    # Call the `are_paths_similar` function to determine similarity
    return are_paths_similar_with_shortest_path(total_distance, total_rating)
 

def are_paths_similar(total_distance, total_rating):
    # Conditions for paths being similar
    if total_distance < 100 and total_rating < 0.1:
        print("Paths are similar (Condition 1 satisfied).")
        return True
    elif total_distance < 200 and total_rating < 0.2:
        print("Paths are similar (Condition 2 satisfied).")
        return True
    elif total_distance < 300 and total_rating < 0.5:
        print("Paths are similar (Condition 3 satisfied).")
        return True
    elif total_distance < 400 and total_rating < 0.6:
        print("Paths are similar (Condition 4 satisfied).")
        return True
    elif total_distance < 500 and total_rating < 0.9:
        print("Paths are similar (Condition 5 satisfied).")
        return True
    elif total_distance < 600 and total_rating < 1.1:
        print("Paths are similar (Condition 6 satisfied).")
        return True
    elif total_distance < 700 and total_rating < 1.2:
        print("Paths are similar (Condition 7 satisfied).")
        return True
    elif total_distance < 800 and total_rating < 1.3:
        print("Paths are similar (Condition 8 satisfied).")
        return True
    elif total_distance > 1000:
        print("Paths are similar (Condition 9 satisfied).")
        return True
    elif total_distance > 500 and total_distance < 700 and total_rating < 1.7:
        print("Paths are similar (Condition 10 satisfied).")
        return True
    # Explicit conditions for paths not being similar
    if total_distance >= 10 and total_distance < 100 and total_rating >= 0.25:
        print("Paths are not similar: Distance between 100 and 200, but rating too high.")
        return False
    elif total_distance >= 100 and total_distance < 200 and total_rating >= 0.31:
            print("Paths are not similar: Distance between 200 and 300, but rating too high.")
            return False
    elif total_distance >= 200 and total_distance < 300 and total_rating >= 0.43:
        print("Paths are not similar: Distance between 200 and 300, but rating too high.")
        return False
    elif total_distance >= 300 and total_distance < 400 and total_rating >= 0.51:
        print("Paths are not similar: Distance between 300 and 400, but rating too high.")
        return False
    elif total_distance >= 400 and total_distance < 500 and total_rating >= 0.80:
        print("Paths are not similar: Distance between 400 and 500, but rating too high.")
        return False
    elif total_distance >= 500 and total_distance < 600 and total_rating >= 1.2:
        print("Paths are not similar: Distance between 500 and 600, but rating too high.")
        return False
    elif total_distance >= 600 and total_distance < 700 and total_rating >= 1.4:
        print("Paths are not similar: Distance between 600 and 700, but rating too high.")
        return False
    elif total_distance >= 700 and total_distance < 800 and total_rating >= 1.7:
        print("Paths are not similar: Distance between 700 and 800, but rating too high.")
        return False       
    



def is_similar_path(path1, path2, distance_threshold=60, rating_threshold=1.0):
    """
    Check if two paths are similar based on:
    1. The total distance of differing edges (must be less than `distance_threshold` meters).
    2. The total rating of differing edges (must be less than `rating_threshold`).

    Parameters:
        path1 (dict): First path with 'edges' as a list of dictionaries.
        path2 (dict): Second path with 'edges' as a list of dictionaries.
        distance_threshold (float): Maximum allowed total distance of differing edges (in meters).
        rating_threshold (float): Maximum allowed total rating of differing edges.

    Returns:
        bool: True if both conditions are met, False otherwise.
    """
    # Extract the edges from both paths
    edges1 = path1['edges']
    edges2 = path2['edges']

    # Convert edges to sets of tuples for comparison
    set_edges1 = {(edge['start_node']['latitude'], edge['start_node']['longitude'],
                   edge['end_node']['latitude'], edge['end_node']['longitude']) for edge in edges1}
    set_edges2 = {(edge['start_node']['latitude'], edge['start_node']['longitude'],
                   edge['end_node']['latitude'], edge['end_node']['longitude']) for edge in edges2}

    # Find the symmetric difference (edges present in one path but not the other)
    edge_difference = set_edges1.symmetric_difference(set_edges2)

    # print(f"Path 1 Edges: {set_edges1}")
    # print(f"Path 2 Edges: {set_edges2}")
    # print(f"Differing Edges: {edge_difference}")
    # print(f"Number of Differing Edges: {len(edge_difference)}")

    # Calculate the total distance and total rating of the differing edges
    total_distance = 0
    weighted_rating_sum = 0
    total_rating = 0

    print("\n--- Calculating Distance and Rating for Each Differing Edge ---")
    for edge in edge_difference:
        # Find the corresponding edge in the original paths to get its length and rating
        for path in [path1, path2]:
            for e in path['edges']:
                if ((e['start_node']['latitude'], e['start_node']['longitude'],
                     e['end_node']['latitude'], e['end_node']['longitude']) == edge or
                    (e['end_node']['latitude'], e['end_node']['longitude'],
                     e['start_node']['latitude'], e['start_node']['longitude']) == edge):
                    # Calculate distance using great_circle
                    coord1 = (e['start_node']['latitude'], e['start_node']['longitude'])
                    coord2 = (e['end_node']['latitude'], e['end_node']['longitude'])
                    edge_length = great_circle(coord1, coord2).meters
                    total_distance += e['length_meters']
                    weighted_rating_sum += e['rating'] * edge_length
                    print("this is the Total Rating of Differing Edges:",weighted_rating_sum)
                    # total_length += edge_length
                    break

                    # Add the rating of the edge
                    # total_rating += e['rating']

                    # Print details for this edge
                    print(f"Edge {edge}:")
                    print(f"  - Start Node: {coord1}")
                    print(f"  - End Node: {coord2}")
                    print(f"  - Distance: {edge_length:.2f} meters")
                    print(f"  - Rating: {e['rating']:.2f}")
                    print(f"  - Cumulative Total Distance: {total_distance:.2f} meters")
                    print(f"  - Cumulative Total Rating: {total_rating:.2f}\n")
                    break

    # Print summary of calculations
    print("--- Final Summary ---")
    # print(f"Total Distance of Differing Edges: {total_distance:.2f} meters")
    # print(f"Total Rating of Differing Edges: {total_rating:.2f}")

    # Compute weighted average rating
    total_rating = (weighted_rating_sum / total_distance) if total_distance > 0 else 0
    print(f"this is the total_rating_of each path{total_rating:.2f} where total distance{total_distance:.2f}")

    # Call the `are_paths_similar` function to determine similarity
    return are_paths_similar(total_distance, total_rating)


def get_nearest_node_from_edge(G_osmnx, x, y):
    # Step 1: Find the nearest edge
    nearest_edge = ox.distance.nearest_edges(G_osmnx, X=x, Y=y)

    # Step 2: Get the two endpoints of the edge
    u, v = nearest_edge[:2]

    # Step 3: Compute distances from (x, y) to both endpoints
    coord_u = (G_osmnx.nodes[u]['y'], G_osmnx.nodes[u]['x'])
    coord_v = (G_osmnx.nodes[v]['y'], G_osmnx.nodes[v]['x'])
    
    dist_u = geodesic(coord_u, (y, x)).meters
    dist_v = geodesic(coord_v, (y, x)).meters

    # Step 4: Return the closer node
    return u if dist_u < dist_v else v

def calculate_k_shortest_paths(G, orig_lat, orig_lon, dest_lat, dest_lon, k):
    """
    Calculates the k-shortest paths between origin and destination using OSMnx.
    """
    # Define reference points and nodes for each metro station
    stations = {
        'ameerpet': {
            'reference': (17.43591167277778, 78.44460292469874),
            'nodes': [
                ('1752938772', '17.4357142', '78.4444857'),
                ('3598258273', '17.4357507', '78.4446926'),
                ('9882291742', '17.4362672', '78.4441159'),
                ('9882291743', '17.4363827', '78.4442892')
            ]
        },
        'mgbs': {
            'reference': (17.378494099997923, 78.48570319141346),  # Example coordinates for MGBS
            'nodes': [
                ('7206794947', '17.37944045350663', '78.48449210855719'),
                ('72067949472', '17.37953418765174', '78.48551325235105'),
                # ('7206794947', '17.37987', '78.4855927'),
                # ('7206794947', '17.37987', '78.4855927')
            ]
        },
        'secunderabad_east': {
            'reference': (17.435862848340108, 78.50556489540021),  # Example coordinates for Secunderabad East
            'nodes': [
                ('308952201', '17.4353509', '78.5055641'),
                ('3670021905', '17.4363595', '78.5051884'),
                ('3685369127', '17.4361413', '78.5053374'),
                ('6884961174', '17.4351193', '78.5055447')
            ]
        }
    }
    # Find the closest station to the origin
    closest_station = None
    min_distance = float('inf')
    for station_name, station_data in stations.items():
        reference_lat, reference_lon = station_data['reference']
        distance_to_reference = haversine(orig_lat, orig_lon, reference_lat, reference_lon)
        print(f"Distance from origin to {station_name}: {distance_to_reference} meters")
        if distance_to_reference < min_distance:
            min_distance = distance_to_reference
            closest_station = station_name

    # Use the closest station's reference and nodes
    closest_station_data = stations[closest_station]
    reference_lat, reference_lon = closest_station_data['reference']
    nodes = closest_station_data['nodes']
    # Check if the origin is within 200 meters of the closest station's reference point
    if min_distance <= 300:
        print(f"Origin is within 200 meters of {closest_station}. Finding nearest node.")
        orig_lat, orig_lon = find_nearest_node_origin(orig_lat, orig_lon, dest_lat, dest_lon, reference_lat, reference_lon, nodes)
    else:
        print(f"Origin is more than 200 meters away from {closest_station}. Using original coordinates.")
        
    G_osmnx = ox.graph_from_point((orig_lat, orig_lon), dist=1000, dist_type='bbox', network_type='walk', simplify=True)
    # orig_node_osmnx = ox.distance.nearest_nodes(G_osmnx, X=orig_lon, Y=orig_lat)
    orig_node_osmnx = get_nearest_node_from_edge(G_osmnx, orig_lon, orig_lat)
    dest_node_osmnx = get_nearest_node_from_edge(G_osmnx, dest_lon, dest_lat)
    # dest_node_osmnx = ox.distance.nearest_nodes(G_osmnx, X=dest_lon, Y=dest_lat)
    k_shortest_paths_osmnx = list(ox.k_shortest_paths(G_osmnx, orig_node_osmnx, dest_node_osmnx, k, weight='length'))

    def calculate_path_details(edge_path):
        total_length = 0
        total_rating = 0
        total_survey_length = 0
        total_survey_rating = 0
        total_crime_rating = 0
        path_edges = []
        # Initialize shop counters
        total_alcoholic_shops = 0
        total_non_alcoholic_shops = 0
        open_shop_count = 0  # Counter for open shops
        
        for u, v in edge_path:
            if not G.has_edge(u, v):
                return None  # Skip paths with missing edges in the database

            # Extract edge attributes
            edge_length = G_osmnx[u][v][0].get('length', great_circle(
                (G_osmnx.nodes[u]['y'], G_osmnx.nodes[u]['x']),
                (G_osmnx.nodes[v]['y'], G_osmnx.nodes[v]['x'])
            ).meters)

            edge_rating = G[u][v].get('rating', 1)  # Default rating if missing
            crime_rating = G[u][v].get('crime_index', 1)
            print("this is data for crime_index", crime_rating)
            shop_data = G[u][v].get('shop_data', '[]')
            shops = []

            try:
                shops = json.loads(shop_data)
            except json.JSONDecodeError:
                print("Invalid shop data format")
                shops = []

            print("This is data for shop:", shop_data)

            processed_shops = []
            current_time = datetime.now().time()

            for shop in shops:
                shop_type = shop.get('shop_type', '')
                # is_restaurant = shop_type.lower() == 'restaurant'  # Check if shop is a restaurant
                opening = shop.get('opening')
                closing = shop.get('closing_time')
                is_open = None
                if shop_type in ['bar', 'liquor_store']:
                        total_alcoholic_shops += 1
                        print(f"Alcoholic shop found. Total alcoholic shops: {total_alcoholic_shops}")
                elif shop_type in ['restaurant', 'Non-Alcoholic']:
                    total_non_alcoholic_shops += 1
                    print(f"Non-alcoholic shop found. Total non-alcoholic shops: {total_non_alcoholic_shops}")
                else:
                    print(f"Shop type '{shop_type}' not classified as alcoholic or non-alcoholic.")

                if opening and closing:
                    try:
                        opening_time = datetime.strptime(opening, '%H:%M').time()
                        closing_time = datetime.strptime(closing, '%H:%M').time()
                        is_open = opening_time <= current_time <= closing_time
                        if is_open:
                            open_shop_count += 1  # Increment open shop counter
                    except ValueError:
                        is_open = None  # Invalid time format

                # processed_shop = {
                #     'name': shop.get('name', ''),
                #     'shop_type': shop_type,
                #     # 'is_restaurant': is_restaurant,
                #     'is_open': is_open,
                #     'coordinates': shop.get('coordinates', {})
                # }

                processed_shop = {
                        'name': shop.get('name', ''),
                        'shop_type': shop_type,
                        'is_open': is_open
                    }
                processed_shops.append(processed_shop)

                print("Processed Shops:", processed_shops)

            # Store only edge-based paths
            path_edges.append({
                # 'edge_id': edge_id,
                'start_node': {
                    'latitude': G_osmnx.nodes[u]['y'],
                    'longitude': G_osmnx.nodes[u]['x']
                },
                'end_node': {
                    'latitude': G_osmnx.nodes[v]['y'],
                    'longitude': G_osmnx.nodes[v]['x']
                },
                'length_meters': round(edge_length, 2),
                'rating': edge_rating,
                'shops': processed_shops[:1] if processed_shops else None
                # 'shops': processed_shops  # Include processed shop data
            })

            

            # if edge_rating > 0.0:
            #     total_length += edge_length
            #     total_rating += edge_length * edge_rating

            # # Store only edge-based paths
            # path_edges.append(((G_osmnx.nodes[u]['y'], G_osmnx.nodes[u]['x']),
            #                    (G_osmnx.nodes[v]['y'], G_osmnx.nodes[v]['x'])))
            
            total_length += edge_length
            total_rating += edge_length * edge_rating
            if edge_rating > 0.0:
                total_survey_length += edge_length
                print("Actual total length",total_survey_length)
                total_survey_rating += edge_length * edge_rating
                total_crime_rating += edge_length * crime_rating
                print("Actual total crime_rating",total_crime_rating)
                print("Actual total rating",total_survey_rating)
        
        if total_length == 0:
            return None
        
        # Calculate final weighted rating
        final_total_rating = round(total_rating / total_length, 2)


        # Determine crime_rating_type based on total_crime_rating
        if total_crime_rating >= 4:
            crime_rating_type = "Generally safe"
        elif 2 <= total_crime_rating < 4:
            crime_rating_type = "Be careful"
        else:
            crime_rating_type = "Be CAUTIOUS"


        # Determine SSI_rating_type based on total_crime_rating
        if total_survey_rating >= 4:
            SSI_rating_type = "Good"
        elif 2 <= total_survey_rating < 4:
            SSI_rating_type = "Fair"
        else:
            SSI_rating_type = "Poor"


        # Get current time added on 08-05-2025
        current_time = datetime.now().time()

        # Determine if current time is within business hours (09:00 to 18:00)
        is_business_hours = datetime.strptime("09:00", "%H:%M").time() <= current_time <= datetime.strptime("18:30", "%H:%M").time()

        if not is_business_hours:
            # Outside of business hours: default to "open"
            non_alcoholic_shop_open = "open"
        else:
            # During business hours: use actual shop opening status
            if open_shop_count > 0:
                non_alcoholic_shop_open = "open"
            else:
                non_alcoholic_shop_open = "closed"

        # #shop are open or alcoholic shop are present  changed on changed on 08-05-2025
        # if open_shop_count > 0:
        #     non_alcoholic_shop_open = "open"
        # else:
        #     non_alcoholic_shop_open = "closed"

        #shop are open or alcoholic shop are present
        if total_alcoholic_shops > 0:
            alcoholic_shop_open = "and liquor stores "
        else:
            alcoholic_shop_open = ""


        return {
            'edges': path_edges,
            'total_length_meters': int(round(total_length)),
            'total_rating': final_total_rating,
            'total_survey_length':round(total_survey_length,2),
            'total_survey_rating': round(float(total_survey_rating) / float(total_survey_length), 2) if float(total_survey_length) != 0 else 0,
            "total_crime_rating" : round(float(total_crime_rating) / float(total_survey_length), 2) if float(total_survey_length) != 0 else 0,
            'total_alcoholic_shops': total_alcoholic_shops,  # New field
            'total_non_alcoholic_shops': total_non_alcoholic_shops,  # New field
            'algorithm': 'OSMnx k-shortest paths',
            'total_open_shop': open_shop_count,  # Include open shop count
            'rating_type': f" {SSI_rating_type} infra, {crime_rating_type}",
            'shop_status': f" Expect {non_alcoholic_shop_open} shops {alcoholic_shop_open}on the way.",
        }

    # Process all k-shortest paths as edges
    paths = []
    for idx, node_path in enumerate(k_shortest_paths_osmnx):
        edge_path = list(zip(node_path[:-1], node_path[1:]))  # Convert nodes to edges
        path_details = calculate_path_details(edge_path)
        if path_details:
            path_details['path_number'] = idx + 1
            paths.append(path_details)

    # Sorting and Filtering
    # if not paths:
    #     return []

    # If no paths are found, return a structured error response
    if not paths:
        return {
            "error": {
                "message": "No valid paths found after processing."
            }
        }
    max_rating_path = max(paths, key=lambda p: p['total_rating'])
    max_crime_rating_path = max(paths, key=lambda p: p['total_crime_rating'])
    # paths.remove(max_rating_path)

    min_distance_path = min(paths, key=lambda p: p['total_length_meters'])
    # paths.remove(min_distance_path)


    print(f"Max Rating Path: {max_rating_path['total_survey_rating']}, Min Distance Path: {min_distance_path['total_length_meters']}")

    # Filter paths based on distance and rating
    filtered_paths = []
    max_rating_value = max_rating_path['total_survey_rating']
    rating_threshold = max_rating_value * 0.40  
    min_allowed_distance = min_distance_path['total_length_meters'] * 1.0
    SD = min_allowed_distance
    dist_max = 1.0
    dist_min = 0.8

    # Formula implementation for normalized distance
    Max_allowed_dist = (1 + 0.8 - ((dist_max - dist_min) / (1.5 * SD))) * SD
    max_allowed_distance = Max_allowed_dist
    print("using formula max allowed distance",max_allowed_distance)

    max_allowed_distance = min_distance_path['total_length_meters'] * 1.20

    for path in paths:
        if (rating_threshold <= path['total_survey_rating'] and min_allowed_distance <= path['total_length_meters'] <= max_allowed_distance):
            # Ensure no duplicate or very similar paths are added
            if not any(is_similar_path(path, filtered_path) for filtered_path in filtered_paths):
                filtered_paths.append(path)
    # Print the filtered paths and their count
    print("Filtered Paths:", filtered_paths)
    print("Total Filtered Paths Count:", len(filtered_paths))


    # return [max_rating_path, min_distance_path] + filtered_paths[:5]
    # Final filterpath logic
    final_filterpath = []
    min_distance_path_added = False

    for filtered_path in filtered_paths:
        if is_similar_path_with_shortest_path(min_distance_path, filtered_path):
            # If a similar path is found, add it to final_filterpath
            final_filterpath.append(filtered_path)
            min_distance_path_added = True

    # If no similar path was found, add min_distance_path itself
    if not min_distance_path_added:
        final_filterpath.append(min_distance_path)

    print("Final Filtered Paths:", final_filterpath)
    print("Final Filtered Paths:", len(final_filterpath))

    # Return the combined result
    return [max_rating_path, max_crime_rating_path] + final_filterpath

