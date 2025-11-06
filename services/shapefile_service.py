import geopandas as gpd
from sqlalchemy import create_engine, text
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from config import Config

def create_table_from_shapefile(db_name, shapefile_path):
    """Creates a MySQL table dynamically based on the shapefile's structure."""
    print(f"Creating table in MySQL for {db_name}...")

    if not os.path.exists(shapefile_path):
        print(f"Shapefile not found: {shapefile_path}. Skipping...")
        return

    try:
        # Read the shapefile
        gdf = gpd.read_file(shapefile_path)
        # Create MySQL Engine
        engine = create_engine(f"mysql+pymysql://{Config.MYSQL_USER}:{Config.MYSQL_PASSWORD}@{Config.MYSQL_HOST}/{db_name}")

        # Extract column names and types
        columns = []
        for column, dtype in gdf.dtypes.items():
            if dtype == "int64":
                columns.append(f"`{column}` BIGINT")
            elif dtype == "float64":
                columns.append(f"`{column}` DOUBLE")
            elif dtype == "object":
                columns.append(f"`{column}` TEXT")
            else:
                columns.append(f"`{column}` TEXT")  # Default type for unknowns

        # Add a primary key
        columns.insert(0, "`id` INT AUTO_INCREMENT PRIMARY KEY")
        # Create table SQL statement
        create_table_query = f"CREATE TABLE IF NOT EXISTS shapefile_data ({', '.join(columns)});"

        with engine.begin() as connection:
            connection.execute(text(create_table_query))

        print(f"Table 'shapefile_data' created successfully in {db_name}!")
    except Exception as e:
        print("Error creating table:", str(e))

def update_database(db_name, shapefile_path):
    """Reads shapefile and updates MySQL database, then updates adjacency_matrix."""
    print(f"Updating database for {db_name}...")

    if not os.path.exists(shapefile_path):
        print(f"Shapefile not found: {shapefile_path}. Skipping...")
        return

    try:
        # Read the shapefile
        gdf = gpd.read_file(shapefile_path)
        # Create MySQL Engine
        engine = create_engine(f"mysql+pymysql://{Config.MYSQL_USER}:{Config.MYSQL_PASSWORD}@{Config.MYSQL_HOST}/{db_name}")

        # Insert data into MySQL (Replace table if already exists)
        gdf.to_sql("shapefile_data", con=engine, if_exists="replace", index=False, method="multi")
        
        print(f"Database {db_name} updated successfully!")

        # Update adjacency_matrix table
        update_query = """
        UPDATE adjacency_matrix a
        JOIN shapefile_data s
        ON (a.node_a = s.start_node AND a.node_b = s.end_node)
        OR (a.node_a = s.end_node AND a.node_b = s.start_node)
        SET 
            a.crime_index = s.crime_index,
            a.rating = s.rating;
        """
        with engine.begin() as connection:
            connection.execute(text(update_query))

        print("Adjacency matrix updated successfully!")

    except Exception as e:
        print("Error updating database:", str(e))

class FileChangeHandler(FileSystemEventHandler):
    def __init__(self, db_name, shapefile_path):
        self.db_name = db_name
        self.shapefile_path = shapefile_path

    def on_modified(self, event):
        if event.src_path.endswith(".shp") or event.src_path.endswith(".gpkg"):
            print(f"Detected change in {event.src_path}")
            update_database(self.db_name, self.shapefile_path)

def start_shapefile_monitoring():
    """Starts monitoring all shapefiles for changes."""
    observers = []
    for db_name, shapefile_path in Config.SHAPEFILE_PATHS.items():
        # Validate the directory containing the shapefile
        directory = os.path.dirname(shapefile_path)
        if not os.path.exists(directory):
            print(f"Directory for {shapefile_path} does not exist. Skipping...")
            continue

        # Initial table creation and database update
        create_table_from_shapefile(db_name, shapefile_path)
        update_database(db_name, shapefile_path)

        # Setup File Watcher
        event_handler = FileChangeHandler(db_name, shapefile_path)
        observer = Observer()
        observer.schedule(event_handler, path=directory, recursive=False)
        observer.start()
        observers.append(observer)
        print(f"Watching for changes in {shapefile_path}...")

    return observers

