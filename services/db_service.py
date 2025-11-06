# services/db_service.py

import mysql.connector
from config import Config

def fetch_graph_data(db_name):
    connection = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=db_name
    )
    cursor = connection.cursor()
    # Fetch data from the updated `shapefile_data` table
    cursor.execute("""
    SELECT sd.start_node, nc_start.latitude AS start_node_latitude, nc_start.longitude AS start_node_longitude, 
    nc_end.latitude AS end_node_latitude, nc_end.longitude AS end_node_longitude 
    FROM shapefile_data sd 
    JOIN node_coordinates nc_start ON sd.start_node = nc_start.node_id 
    JOIN node_coordinates nc_end ON sd.end_node = nc_end.node_id 
    WHERE sd.rating IS NOT NULL;
    """)
    start_nodes = cursor.fetchall()
    cursor.execute("""
    SELECT sd.end_node, nc_start.latitude AS start_node_latitude, nc_start.longitude AS start_node_longitude, 
    nc_end.latitude AS end_node_latitude, nc_end.longitude AS end_node_longitude 
    FROM shapefile_data sd 
    JOIN node_coordinates nc_start ON sd.start_node = nc_start.node_id 
    JOIN node_coordinates nc_end ON sd.end_node = nc_end.node_id 
    WHERE sd.rating IS NOT NULL;
    """)
    end_nodes = cursor.fetchall()
    # cursor.execute("""
    # SELECT am.node_a, am.node_b, am.distance, 
    # CASE WHEN sd.rating IS NOT NULL THEN sd.rating ELSE am.rating END AS rating 
    # FROM adjacency_matrix am 
    # LEFT JOIN shapefile_data sd ON am.node_a = sd.start_node AND am.node_b = sd.end_node
    # """)
    cursor.execute("""
    SELECT am.node_a, am.node_b, am.distance, am.rating, am.crime_index, am.shop_data
    FROM adjacency_matrix am
    
    """)

    edges = cursor.fetchall()
    cursor.close()
    connection.close()
    return start_nodes, end_nodes, edges