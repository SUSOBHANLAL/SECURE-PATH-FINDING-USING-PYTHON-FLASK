import requests
import mysql.connector
import json
import re
from datetime import datetime

# Database connection details
db_config = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': 'admin',
    'database': 'mgbsmetro'
}

def connect_db():
    try:
        conn = mysql.connector.connect(**db_config)
        print("Database connected successfully.")
        return conn
    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None

def get_node_coordinates(node_id):
    conn = connect_db()
    if conn is None:
        return None, None

    cursor = conn.cursor()
    query = "SELECT latitude, longitude FROM node_coordinates WHERE node_id = %s"
    cursor.execute(query, (node_id,))
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return result[0], result[1]
    return None, None

def interpolate_coordinates(lat1, lon1, lat2, lon2, num_points=5):
    points = []
    for i in range(num_points + 1):
        fraction = i / num_points
        lat = lat1 + (lat2 - lat1) * fraction
        lon = lon1 + (lon2 - lon1) * fraction
        points.append((lat, lon))
    return points

def extract_opening_hours(opening_hours):
    """Extracts opening and closing times in HH:MM format."""
    if not opening_hours:
        return None, None
    
    # Extract times in HH:MM format using regex
    time_pattern = re.findall(r'(\d{1,2}:\d{2})', opening_hours)
    
    if len(time_pattern) >= 2:
        return time_pattern[0], time_pattern[1]  # Opening and closing time
    elif len(time_pattern) == 1:
        return time_pattern[0], None  # Only opening time found
    return None, None

def get_nearby_places(lat, lon, radius=150):
    overpass_url = "http://overpass-api.de/api/interpreter"
    
    overpass_query = f"""
    [out:json];
    (
    /* Non-Alcoholic Places */
    node(around:{radius},{lat},{lon})["amenity"~"restaurant|cafe|fast_food|food_court|tea|coffee|hotel|pg|mess|dhaba"];
    way(around:{radius},{lat},{lon})["amenity"~"restaurant|cafe|fast_food|food_court|tea|coffee|hotel|pg|mess|dhaba"];
    relation(around:{radius},{lat},{lon})["amenity"~"restaurant|cafe|fast_food|food_court|tea|coffee|hotel|pg|mess|dhaba"];

    node(around:{radius},{lat},{lon})["shop"~"supermarket|convenience|grocery|bakery|butcher|deli|tea|coffee|dairy"];
    way(around:{radius},{lat},{lon})["shop"~"supermarket|convenience|grocery|bakery|butcher|deli|tea|coffee|dairy"];
    relation(around:{radius},{lat},{lon})["shop"~"supermarket|convenience|grocery|bakery|butcher|deli|tea|coffee|dairy"];

    /* Specific Food Categories */
    node(around:{radius},{lat},{lon})["cuisine"~"vegetarian|south_indian|seafood|pizza|north_indian|italian|buffet"];
    way(around:{radius},{lat},{lon})["cuisine"~"vegetarian|south_indian|seafood|pizza|north_indian|italian|buffet"];
    relation(around:{radius},{lat},{lon})["cuisine"~"vegetarian|south_indian|seafood|pizza|north_indian|italian|buffet"];

    /* Other Relevant Places */
    node(around:{radius},{lat},{lon})["amenity"~"hospital|bus_station|auto_rickshaw_stand|bicycle_rental|taxi"];
    way(around:{radius},{lat},{lon})["amenity"~"hospital|bus_station|auto_rickshaw_stand|bicycle_rental|taxi"];
    relation(around:{radius},{lat},{lon})["amenity"~"hospital|bus_station|auto_rickshaw_stand|bicycle_rental|taxi"];

    node(around:{radius},{lat},{lon})["leisure"~"park"];
    way(around:{radius},{lat},{lon})["leisure"~"park"];
    relation(around:{radius},{lat},{lon})["leisure"~"park"];

    node(around:{radius},{lat},{lon})["shop"~"pizza|biriyani|tiffin|chaaya|fruit"];
    way(around:{radius},{lat},{lon})["shop"~"pizza|biriyani|tiffin|chaaya|fruit"];
    relation(around:{radius},{lat},{lon})["shop"~"pizza|biriyani|tiffin|chaaya|fruit"];

    /* Repair Shops */
    node(around:{radius},{lat},{lon})["shop"~"car_repair|motorcycle_repair|bicycle_repair|electronics_repair"];
    way(around:{radius},{lat},{lon})["shop"~"car_repair|motorcycle_repair|bicycle_repair|electronics_repair"];
    relation(around:{radius},{lat},{lon})["shop"~"car_repair|motorcycle_repair|bicycle_repair|electronics_repair"];

    /* Malls and Shopping Centers */
    node(around:{radius},{lat},{lon})["shop"~"mall|shopping_mall"];
    way(around:{radius},{lat},{lon})["shop"~"mall|shopping_mall"];
    relation(around:{radius},{lat},{lon})["shop"~"mall|shopping_mall"];

    /* Specific Retail Stores */
    node(around:{radius},{lat},{lon})["shop"~"dmart|reliance_digital"];
    way(around:{radius},{lat},{lon})["shop"~"dmart|reliance_digital"];
    relation(around:{radius},{lat},{lon})["shop"~"dmart|reliance_digital"];

    /* Alcoholic Places */
    node(around:{radius},{lat},{lon})["amenity"~"bar|pub|nightclub|biergarten|stripclub"];
    way(around:{radius},{lat},{lon})["amenity"~"bar|pub|nightclub|biergarten|stripclub"];
    relation(around:{radius},{lat},{lon})["amenity"~"bar|pub|nightclub|biergarten|stripclub"];

    node(around:{radius},{lat},{lon})["shop"~"alcohol|wine|beverages|liquor"];
    way(around:{radius},{lat},{lon})["shop"~"alcohol|wine|beverages|liquor"];
    relation(around:{radius},{lat},{lon})["shop"~"alcohol|wine|beverages|liquor"];
    );
    out center;
    """



    # response = requests.get(overpass_url, params={"data": overpass_query})
   

    response = requests.get(overpass_url, params={"data": overpass_query})
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to fetch places for {lat}, {lon}. Status code: {response.status_code}")
        return {}

def process_adjacency_matrix():
    conn = connect_db()
    if conn is None:
        return

    cursor = conn.cursor()
    
    # Select rows from adjacency_matrix where rating > 0.0
    query = "SELECT id, node_a, node_b FROM adjacency_matrix WHERE rating > 0.0"
    cursor.execute(query)
    rows = cursor.fetchall()

    for row in rows:
        id, node_a, node_b = row

        lat1, lon1 = get_node_coordinates(node_a)
        lat2, lon2 = get_node_coordinates(node_b)

        if not all([lat1, lon1, lat2, lon2]):
            print(f"Skipping row {id}: Missing coordinates.")
            continue

        intermediate_points = interpolate_coordinates(lat1, lon1, lat2, lon2, num_points=5)

        restaurants = []

        for lat, lon in intermediate_points:
            places_data = get_nearby_places(lat, lon, radius=100)
            
            for element in places_data.get('elements', []):
                tags = element.get('tags', {})
                name = tags.get('name', 'Unknown')
                shop_type = tags.get('amenity', 'Unknown')
                shop_lat = element.get('lat', None)
                shop_lon = element.get('lon', None)
                opening_hours = tags.get('opening_hours', None)

                open_time, close_time = extract_opening_hours(opening_hours)

                shop_category = "Non-Alcoholic"
                if shop_type in ["bar", "pub", "nightclub", "biergarten", "stripclub", "alcohol", "wine", "beverages", "liquor"]:
                    shop_category = "Alcoholic"

                restaurants.append({
                    "name": name,
                    "type": shop_type,
                    "coordinates": {"lat": shop_lat, "lon": shop_lon},
                    "shop_type": shop_category,
                    "opening": open_time,
                    "closing_time": close_time
                })

        shop_data_json = json.dumps(restaurants)

        try:
            # Update using the id (primary key) for accuracy
            update_query = "UPDATE adjacency_matrix SET shop_data = %s WHERE id = %s"
            cursor.execute(update_query, (shop_data_json, id))
            conn.commit()
            print(f"Updated shop_data for adjacency_matrix.id = {id}.")
        except mysql.connector.Error as e:
            print(f"Error updating id {id}: {e}")
            conn.rollback()

    conn.close()
    print("Finished updating shop_data in adjacency_matrix.")

if __name__ == '__main__':
    process_adjacency_matrix()