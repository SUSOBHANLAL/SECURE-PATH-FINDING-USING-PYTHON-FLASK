# routes/paths.py

from flask import Blueprint, request, jsonify
from services.metro_service import find_closest_station, calculate_walking_distance_osmnx
from services.graph_service import build_graph, calculate_k_shortest_paths
from services.db_service import fetch_graph_data
from utils.exceptions import handle_exceptions
from metro import metro_stations  # Import metro_stations



from math import radians, sin, cos, sqrt, atan2  # <-- Add this line
import osmnx as ox
import networkx as nx

paths_bp = Blueprint('paths', __name__)

@paths_bp.route('/', methods=['GET'])
@handle_exceptions
def get_paths():
    try:
        # Parse query parameters
        orig_lat = float(request.args.get('orig_lat'))
        orig_lon = float(request.args.get('orig_lon'))
        dest_lat = float(request.args.get('dest_lat'))
        dest_lon = float(request.args.get('dest_lon'))
        k = int(request.args.get('k', 100))  # Number of shortest paths to compute

        # Calculate the distance between origin and destination using OSMnx
        distance_between_points = calculate_walking_distance_osmnx(orig_lat, orig_lon, dest_lat, dest_lon)

        # Determine the value of k based on distance
        if distance_between_points < 200:
            k = 3
        elif 200 <= distance_between_points < 300:
            k = 7
        elif 300 <= distance_between_points < 400:
            k = 10
        elif 400 <= distance_between_points < 500:
            k = 13
        elif 500 <= distance_between_points < 600:
            k = 15
        elif 600 <= distance_between_points < 700:
            k = 20
        elif 700 <= distance_between_points < 800:
            k = 25
        elif 800 <= distance_between_points < 900:
                k = 30
        elif 1000 <= distance_between_points < 1490:  # Fixed indentation
            k = 40
        else:
            return jsonify({
                "error": "The distance between origin and destination must be within 1500 meters",
                "calculated_distance_meters": distance_between_points
            }), 400



        # Check if distance exceeds 1500 meters
        if distance_between_points > 1500:
            return jsonify({
                "error": "The distance between origin and destination must be within 1500 meters",
                "calculated_distance_meters": distance_between_points
            }), 400

        # Find the closest metro stations for origin and destination
        orig_station, orig_db = find_closest_station(orig_lat, orig_lon)
        dest_station, dest_db = find_closest_station(dest_lat, dest_lon)

        # Get coordinates of the closest metro stations
        orig_station_lat, orig_station_lon, _ = metro_stations[orig_station]
        dest_station_lat, dest_station_lon, _ = metro_stations[dest_station]

        # Calculate distances from origin/destination to their closest metro stations using OSMnx
        orig_to_station_distance = calculate_walking_distance_osmnx(orig_lat, orig_lon, orig_station_lat, orig_station_lon)
        dest_to_station_distance = calculate_walking_distance_osmnx(dest_lat, dest_lon, dest_station_lat, dest_station_lon)

        # Check if either distance is greater than 1500 meters
        if orig_to_station_distance > 1500 or dest_to_station_distance > 1500:
            return jsonify({
                "error": "Either origin or destination is too far from the nearest metro station.",
                "origin_to_station_distance_meters": orig_to_station_distance,
                "destination_to_station_distance_meters": dest_to_station_distance
            }), 400

        # Fetch graph data from the database
        start_nodes, end_nodes, edges = fetch_graph_data(orig_db)

        # Build the graph
        G = build_graph(start_nodes, end_nodes, edges)

        # Use OSMnx to get the k-shortest paths
        paths = calculate_k_shortest_paths(G, orig_lat, orig_lon, dest_lat, dest_lon, k)

        # Return all paths
        return jsonify(paths=paths)
    except Exception as e:
        print("An error occurred:", str(e))
        return jsonify(error=str(e)), 500
    



# # ------------- Helper Functions -------------
# from math import radians, sin, cos, sqrt, atan2  # <-- Make sure these are imported at top
# from flask import jsonify
# import osmnx as ox
# import networkx as nx


# def get_route_coordinates(route_nodes, gdf_nodes):
#     return [(gdf_nodes.loc[node].y, gdf_nodes.loc[node].x) for node in route_nodes]


# def haversine(p1, p2):
#     R = 6371000  # Earth radius in meters
#     lat1, lon1 = map(radians, p1)
#     lat2, lon2 = map(radians, p2)

#     dlon = lon2 - lon1
#     dlat = lat2 - lat1

#     a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
#     c = 2 * atan2(sqrt(a), sqrt(1 - a))

#     return R * c  # Distance in meters


# # ------------- Route: Match Rider -------------
# @paths_bp.route('/match_rider', methods=['POST'])
# def match_rider():
#     data = request.get_json()

#     """
#     Expected JSON input:
#     {
#         "origin": [lat, lon],
#         "destination": [lat, lon],
#         "rider_origin": [lat, lon],
#         "rider_destination": [lat, lon]
#     }
#     """

#     try:
#         origin_coords = tuple(data['origin'])
#         destination_coords = tuple(data['destination'])
#         rider_origin = tuple(data['rider_origin'])
#         rider_destination = tuple(data['rider_destination'])
#     except KeyError:
#         return jsonify({"error": "Missing required coordinate field in input"}), 400
#     except Exception as e:
#         return jsonify({"error": f"Invalid input format: {str(e)}"}), 400

#     try:
#         # place_name = "Mumbai, Maharashtra, India"
#         # G = ox.graph_from_place(place_name, network_type="drive")
#         G = ox.graph_from_point(origin_coords, dist=1000, network_type="drive")

#         orig_node = ox.distance.nearest_nodes(G, X=origin_coords[1], Y=origin_coords[0])
#         dest_node = ox.distance.nearest_nodes(G, X=destination_coords[1], Y=destination_coords[0])

#         # Handle special case: origin and destination are the same
#         if orig_node == dest_node:
#             rider_orig_dist = haversine(origin_coords, rider_origin)
#             rider_dest_dist = haversine(destination_coords, rider_destination)

#             if rider_orig_dist <= 300 and rider_dest_dist <= 300:
#                 return jsonify({
#                     "route_matched": True,
#                     "route_coords_whole":"route_coords_whole",
#                     "reason": "Same start and end point; rider is within walking distance.",
#                     "rider_origin_distance_meters": round(rider_orig_dist, 2),
#                     "rider_destination_distance_meters": round(rider_dest_dist, 2),
#                     "route": [[float(x) for x in origin_coords]]  # Dummy route
#                 })
#             else:
#                 return jsonify({
#                     "route_matched": False,
#                     "route_coords_whole":"route_coords_whole",
#                     "reason": "Rider pickup or drop-off is not within 300 meters of the location",
#                     "rider_origin_distance_meters": round(rider_orig_dist, 2),
#                     "rider_destination_distance_meters": round(rider_dest_dist, 2)
#                 })

#         # Get shortest path
#         k = 1
#         routes_nodes = list(ox.k_shortest_paths(G, orig_node, dest_node, k=k, weight="length"))

#         if not routes_nodes:
#             return jsonify({
#                 "route_matched": False,
#                 "reason": "No route found between origin and destination."
#             }), 400

#         # Get node coordinates from graph
#         gdf_nodes, gdf_edges = ox.graph_to_gdfs(G)

#         # Extract all possible route coordinates
#         route_coords_list = []
#         route_coords_whole = []
#         for route in routes_nodes:
#             route_coords = get_route_coordinates(route, gdf_nodes)
#             route_coords_list.append(route_coords)
#             route_coords_whole.append(route_coords)


#         # Use first route for matching
#         route_origin = route_coords_list[0][0]  # First point of first route
#         rider_orig_dist = haversine(route_origin, rider_origin)

#         rider_dest_matched = False
#         matched_point_index = None
#         matched_point_dist = None

#         for route_coords in route_coords_list:
#             for idx, coord in enumerate(route_coords):
#                 dist = haversine(coord, rider_destination)
#                 if dist <= 300:
#                     rider_dest_matched = True
#                     matched_point_index = idx
#                     matched_point_dist = dist
#                     break
#             if rider_dest_matched:
#                 break

#         if rider_dest_matched:
#             print(f"Rider destination matched within {matched_point_dist:.2f} meters at index {matched_point_index}.")
#         else:
#             print("No matching point found within 300 meters.")
        
#         print("Thie whole ", route_coords_whole)

#         # Final result
#         if rider_orig_dist <= 300 and rider_dest_matched:
#             return jsonify({
#                 "route_matched": True,
#                 "route_coords_whole":"route_coords_whole",
#                 "route": [[float(lat), float(lon)] for lat, lon in route_coords_list[0]],
#                 "rider_origin_distance_meters": round(rider_orig_dist, 2),
#                 "rider_destination_distance_meters": round(matched_point_dist, 2),
#                 "matched_at_point_index": matched_point_index
#             })
#         else:
#             return jsonify({
#                 "route_matched": False,
#                 "route_coords_whole":"route_coords_whole",
#                 "reason": "Rider pickup or drop-off is not within 300 meters of the route",
#                 "rider_origin_distance_meters": round(rider_orig_dist, 2),
#                 "rider_destination_match": rider_dest_matched
#             })

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500




##---------------------------------------------------new code  ---------------------------

##------------------------------------------------------------------------------------------
from flask import Blueprint, request, jsonify
from math import radians, sin, cos, sqrt, atan2
import networkx as nx
import osmnx as ox
import folium

# Initialize Flask Blueprint
from math import radians, sin, cos, sqrt, atan2

def haversine(p1, p2):
    """
    Calculate the great-circle distance between two points on Earth using the Haversine formula.
    
    Parameters:
        p1 (tuple): Latitude, Longitude of point 1 (in decimal degrees)
        p2 (tuple): Latitude, Longitude of point 2 (in decimal degrees)

    Returns:
        float: Distance between p1 and p2 in meters
    """
    # Radius of Earth in meters
    R = 6371000

    # Unpack latitude and longitude from input tuples
    lat1, lon1 = p1
    lat2, lon2 = p2

    # Convert degrees to radians
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])

    # Difference in coordinates
    dlon = lon2 - lon1
    dlat = lat2 - lat1

    # Haversine formula
    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    # Distance in meters
    distance = R * c

    return distance


def get_route_coordinates(route_nodes, gdf_nodes):
    return [(gdf_nodes.loc[node].y, gdf_nodes.loc[node].x) for node in route_nodes]


def haversine(p1, p2):
    R = 6371000  # Earth radius in meters
    lat1, lon1 = map(radians, p1)
    lat2, lon2 = map(radians, p2)

    dlon = lon2 - lon1
    dlat = lat2 - lat1

    a = sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c  # Distance in meters


def find_nearest_node(G, lat, lon):
    return ox.distance.nearest_nodes(G, X=lon, Y=lat)


def calculate_total_distance(G, route):
    return sum(nx.shortest_path_length(G, source=u, target=v, weight='length') for u, v in zip(route[:-1], route[1:]))


def find_closest_point_on_route(point, route_coords):
    """
    Returns the coordinate from `route_coords` that is closest to `point`
    """
    min_dist = float('inf')
    closest_coord = None

    for coord in route_coords:
        dist = haversine(point, coord)
        if dist < min_dist:
            min_dist = dist
            closest_coord = coord

    return closest_coord, min_dist


def create_modified_route(G, gdf_nodes, driver_origin_node, driver_dest_node, pickup_point, dropoff_point):
    """
    Creates a modified route passing through pickup and dropoff points.
    """
    # Nearest nodes on graph
    pickup_node = ox.distance.nearest_nodes(G, X=pickup_point[1], Y=pickup_point[0])
    dropoff_node = ox.distance.nearest_nodes(G, X=dropoff_point[1], Y=dropoff_point[0])

    try:
        path1 = nx.shortest_path(G, driver_origin_node, pickup_node, weight='length')
        path2 = nx.shortest_path(G, pickup_node, dropoff_node, weight='length')
        path3 = nx.shortest_path(G, dropoff_node, driver_dest_node, weight='length')

        full_route = path1 + path2[1:] + path3[1:]
        full_route_coords = get_route_coordinates(full_route, gdf_nodes)

        return full_route_coords, calculate_total_distance(G, full_route)

    except nx.NetworkXNoPath:
        return None, None


def visualize_routes(result):
    # Extract data from result
    try:
        original_route = result['original_route']
        modified_route = result.get('modified_route', [])
        rider_pickup = result['rider_pickup_point']
        rider_dropoff = result['rider_dropoff_point']
        driver_origin = result['original_route'][0]
        driver_destination = result['original_route'][-1]
    except Exception as e:
        print("Visualization error:", str(e))
        return

    # Center map at average of all coordinates
    lat_center = (driver_origin[0] + driver_destination[0]) / 2
    lon_center = (driver_origin[1] + driver_destination[1]) / 2
    m = folium.Map(location=[lat_center, lon_center], zoom_start=14)

    # Add Original Route (Blue)
    folium.PolyLine(original_route, color="blue", weight=2.5, opacity=1, tooltip="Original Route").add_to(m)

    # Add Modified Route (Red) if available
    if modified_route:
        folium.PolyLine(modified_route, color="red", weight=2.5, opacity=1, tooltip="Modified Route").add_to(m)

    # Add markers
    folium.Marker(driver_origin, popup="🚗 Driver Origin", icon=folium.Icon(color="green")).add_to(m)
    folium.Marker(driver_destination, popup="🏁 Driver Destination", icon=folium.Icon(color="purple")).add_to(m)
    folium.Marker(rider_pickup, popup="🟡 Rider Pickup", icon=folium.Icon(color="orange")).add_to(m)
    folium.Marker(rider_dropoff, popup="🟠 Rider Dropoff", icon=folium.Icon(color="darkorange")).add_to(m)

    # Save map
    m.save("routes_comparison.html")
    print("✅ Map saved as 'routes_comparison.html'. Opening in browser...")

    # Open in browser
    import webbrowser
    webbrowser.open("routes_comparison.html")


@paths_bp.route('/match_rider', methods=['POST'])
def match_route():
    data = request.get_json()

    """
    Expected JSON input:
    {
        "origin": [lat, lon],
        "destination": [lat, lon],
        "rider_origin": [lat, lon],
        "rider_destination": [lat, lon]
    }
    """

    try:
        driver_origin = tuple(data['origin'])
        driver_destination = tuple(data['destination'])
        rider_origin = tuple(data['rider_origin'])
        rider_destination = tuple(data['rider_destination'])
    except KeyError as e:
        return jsonify({"error": f"Missing required coordinate field: {str(e)}"}), 400
    except Exception as e:
        return jsonify({"error": f"Invalid input format: {str(e)}"}), 400

    try:
        straight_line_dist = haversine(driver_origin, driver_destination)
        dist_for_graph = max(straight_line_dist * 1.5, 2000)  # Add buffer
        # G = ox.graph_from_point(driver_origin, dist=int(dist_for_graph), network_type="drive")
        # Fetch graph around driver origin
        G = ox.graph_from_point(driver_origin, dist=int(dist_for_graph), network_type="drive")

        # Find nearest nodes
        do_node = find_nearest_node(G, *driver_origin)
        dd_node = find_nearest_node(G, *driver_destination)
        ro_node = find_nearest_node(G, *rider_origin)
        rd_node = find_nearest_node(G, *rider_destination)

        # Route A: Direct route (Driver origin -> Driver destination)
        try:
            route_a_nodes = nx.shortest_path(G, do_node, dd_node, weight='length')
        except nx.NetworkXNoPath:
            return jsonify({"error": "No path found from driver origin to destination."}), 400

        gdf_nodes, _ = ox.graph_to_gdfs(G)
        route_a_coords = get_route_coordinates(route_a_nodes, gdf_nodes)
        dist_a = calculate_total_distance(G, route_a_nodes)

        # Check if rider pickup/dropoff are within 300m of the original route
        pickup_closest, pickup_dist = find_closest_point_on_route(rider_origin, route_a_coords)
        dropoff_closest, dropoff_dist = find_closest_point_on_route(rider_destination, route_a_coords)

        within_pickup_radius = pickup_dist <= 300
        within_dropoff_radius = dropoff_dist <= 300

        if not (within_pickup_radius or within_dropoff_radius):
            return jsonify({
                "route_matched": False,
                "reason": "Rider pickup or dropoff not within 300 meters of the route.",
                "pickup_distance_meters": round(pickup_dist, 2),
                "dropoff_distance_meters": round(dropoff_dist, 2)
            })

        # Use closest points if within range
        adjusted_pickup = pickup_closest if within_pickup_radius else rider_origin
        adjusted_dropoff = dropoff_closest if within_dropoff_radius else rider_destination

        # Create modified route using adjusted pickup/dropoff
        modified_route_coords, dist_b = create_modified_route(
            G, gdf_nodes, do_node, dd_node, adjusted_pickup, adjusted_dropoff
        )

        if not modified_route_coords:
            return jsonify({
                "route_matched": False,
                "reason": "Could not compute valid route via rider's location."
            })

        # Compare distances
        diff_percent = ((dist_b - dist_a) / dist_a) * 100 if dist_a > 0 else float('inf')
        tolerance = 10  # percent
        use_route_b = diff_percent <= tolerance

        result = {
            "route_matched": bool(use_route_b),
            "original_route": [[float(lat), float(lon)] for lat, lon in route_a_coords],
            "modified_route": [[float(lat), float(lon)] for lat, lon in modified_route_coords],
            "original_distance_meters": round(dist_a),
            "modified_distance_meters": round(dist_b),
            "difference_percent": round(diff_percent, 2),
            "reason": "Modified route accepted due to <10% detour." if use_route_b else "Detour exceeds 10% threshold.",
            "rider_pickup_point": list(rider_origin),
            "rider_dropoff_point": list(rider_destination),
            "pickup_closest_point": list(adjusted_pickup),
            "dropoff_closest_point": list(adjusted_dropoff),
            "pickup_distance_meters": round(pickup_dist, 2),
            "dropoff_distance_meters": round(dropoff_dist, 2)
        }

        # visualize_routes(result)## to  see in notepad 
        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 500