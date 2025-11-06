import osmnx as ox
import networkx as nx
from geopy.distance import geodesic
import mysql.connector

# Define the central coordinates
central_lat, central_lon = 17.378494099997923, 78.48570319141346  # mgbsmetro Metro Station coordinates

# Fetch the graph data from OSM (maximum required radius)
max_radius = 1600
G = ox.graph_from_point((central_lat, central_lon), dist=max_radius, network_type='walk')

# Extract nodes and edges from the graph
nodes, edges = ox.graph_to_gdfs(G, nodes=True, edges=True)

# Database connection
db_name = "mgbsmetro"
db_connection = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password="admin"
)
cursor = db_connection.cursor()

# Check if the database exists, if not, create it
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
cursor.execute(f"USE {db_name}")

# Create necessary tables
# Create necessary tables
cursor.execute("""
    CREATE TABLE IF NOT EXISTS node_coordinates (
        node_id BIGINT PRIMARY KEY,
        latitude DOUBLE,
        longitude DOUBLE
    );
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS adjacency_matrix (
        node_a BIGINT,
        node_b BIGINT,
        distance DOUBLE,
        rating DOUBLE,
        id INT NOT NULL AUTO_INCREMENT,
        shop_data JSON,
        crime_index DOUBLE DEFAULT 0,
        PRIMARY KEY (id),
        UNIQUE (node_a, node_b)
    );
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS paths (
        path_id BIGINT AUTO_INCREMENT PRIMARY KEY,
        total_length DOUBLE
    );
""")

# SQL queries for inserting data
insert_node_query = """
    INSERT INTO node_coordinates (node_id, latitude, longitude)
    VALUES (%s, %s, %s)
    ON DUPLICATE KEY UPDATE latitude=VALUES(latitude), longitude=VALUES(longitude);
"""

insert_edge_query = """
    INSERT INTO adjacency_matrix (node_a, node_b, distance, rating)
    VALUES (%s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE distance=VALUES(distance), rating=VALUES(rating);
"""

insert_path_query = """
    INSERT INTO paths (total_length)
    VALUES (%s);
"""

# Function to process paths for all nodes within the current radius
def process_paths_within_radius(G_sub, current_radius):
    print(f"Processing paths within radius: {current_radius} meters")
    for node in G_sub.nodes:
        lat, lon = G_sub.nodes[node]['y'], G_sub.nodes[node]['x']
        cursor.execute(insert_node_query, (node, lat, lon))

    for u, v, data in G_sub.edges(data=True):
        distance = data.get('length', 0)
        rating = 0.0  # Example static rating
        cursor.execute(insert_edge_query, (u, v, distance, rating))

    # Compute all-pairs shortest paths within the subgraph
    all_paths = dict(nx.all_pairs_dijkstra_path_length(G_sub, weight='length'))
    for origin, destinations in all_paths.items():
        for destination, length in destinations.items():
            if origin != destination:
                cursor.execute(insert_path_query, (length,))

    db_connection.commit()

# Incremental radius processing
current_radius = 200
while current_radius <= max_radius:
    print(f"Processing for radius: {current_radius} meters...")
   
    # Filter nodes within the current radius using geopy's geodesic distance
    filtered_nodes = nodes[
        nodes.apply(lambda row: geodesic((central_lat, central_lon), (row['y'], row['x'])).meters <= current_radius, axis=1)
    ]
   
    subgraph_nodes = filtered_nodes.index
    G_sub = G.subgraph(subgraph_nodes)
    process_paths_within_radius(G_sub, current_radius)
    current_radius += 200

# Close the database connection
cursor.close()
db_connection.close()
print("Data processing completed for all radii.")