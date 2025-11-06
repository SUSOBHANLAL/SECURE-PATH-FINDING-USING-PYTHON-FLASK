

# from flask import Flask
# from routes.paths import paths_bp
# from services.shapefile_service import start_shapefile_monitoring

# app = Flask(__name__)

# # Register blueprints
# # app.register_blueprint(paths_bp, url_prefix='/api/get_paths')
# # app.register_blueprint(paths_bp, url_prefix='/api7/')

# # Register the same blueprint under two different prefixes with unique names
# app.register_blueprint(paths_bp, url_prefix='/api7/')            # Default name 'paths'



# # Start shapefile monitoring
# observers = start_shapefile_monitoring()

# @app.route('/health', methods=['GET'])
# def health_check():
#     return {"status": "ok"}, 200

# @app.teardown_appcontext
# def shutdown_observers(exception=None):
#     """ Gracefully stop observers when Flask shuts down """
#     for observer in observers:
#         observer.stop()
#         observer.join()

# if __name__ == '__main__':
#     try:
#         app.run(host='0.0.0.0', debug=True, port=7000)
#     except KeyboardInterrupt:
#         print("Shutting down observers...")
#         shutdown_observers()


#----------------------------------------------------------------------------------------------------------------------------------------------------
from flask import Flask
from routes.paths import paths_bp
from services.shapefile_service import start_shapefile_monitoring
import threading
import pymongo
from bson.objectid import ObjectId
from datetime import datetime, time as dtime, timedelta
import time
import pytz

# Set Indian Timezone
IST = pytz.timezone('Asia/Kolkata')

# MongoDB Backup Config
uri = "mongodb://admin:%401209mongadminuser@43.205.87.15:27017/tutemprod?authSource=admin"
PROD_DB_NAME = "tutemprod"
BACKUP_DB_NAME = "tutemprod_backup"

# Connect to MongoDB
client = pymongo.MongoClient(uri)
prod_db = client[PROD_DB_NAME]
backup_db = client[BACKUP_DB_NAME]

# Flask App Setup
app = Flask(__name__)

# Register blueprints
app.register_blueprint(paths_bp, url_prefix='/api7/')

# Start shapefile monitoring
observers = start_shapefile_monitoring()

@app.route('/health', methods=['GET'])
def health_check():
    return {"status": "ok"}, 200

@app.teardown_appcontext
def shutdown_observers(exception=None):
    """Gracefully stop observers when Flask shuts down"""
    for observer in observers:
        observer.stop()
        observer.join()

# === MongoDB Backup Functions ===
def get_last_backup_time(collection_name):
    meta_collection = backup_db["_backup_metadata"]
    doc = meta_collection.find_one({"collection": collection_name})
    if doc:
        return doc["last_backup"]
    return None

def update_last_backup_time(collection_name, timestamp):
    meta_collection = backup_db["_backup_metadata"]
    meta_collection.update_one(
        {"collection": collection_name},
        {"$set": {"last_backup": timestamp}},
        upsert=True
    )

def backup_collection(collection_name):
    print(f"[{datetime.now(IST)}] Syncing collection: {collection_name}")
    prod_collection = prod_db[collection_name]
    backup_collection = backup_db[collection_name]

    last_backup = get_last_backup_time(collection_name)

    if last_backup:
        query = {"_id": {"$gt": ObjectId.from_datetime(last_backup)}}
    else:
        query = {}  # First run: copy everything

    docs = prod_collection.find(query).sort("_id", pymongo.ASCENDING)

    count = 0
    for doc in docs:
        backup_collection.replace_one({"_id": doc["_id"]}, doc, upsert=True)
        count += 1

    if count > 0:
        latest_time = doc["_id"].generation_time
        update_last_backup_time(collection_name, latest_time)
        print(f"[{datetime.now(IST)}] Inserted/Updated {count} documents in '{collection_name}'")
    else:
        print(f"[{datetime.now(IST)}] No changes found in '{collection_name}'")

def full_backup():
    print(f"[{datetime.now(IST)}] Running daily backup...")
    collections = prod_db.list_collection_names()
    for collection_name in collections:
        if collection_name.startswith("system."):
            continue
        backup_collection(collection_name)
    print(f"[{datetime.now(IST)}] Daily backup completed.")

def run_daily_at(target_time):
    """Runs the backup function once daily at the specified time (in IST)."""
    while True:
        now = datetime.now(IST)
        target = datetime.combine(now.date(), target_time, tzinfo=IST)

        if now >= target:
            target += timedelta(days=1)

        sleep_seconds = (target - now).total_seconds()
        print(f"[{datetime.now(IST)}] Sleeping until next scheduled backup: {target.strftime('%Y-%m-%d %H:%M:%S')} IST")
        time.sleep(sleep_seconds)

        try:
            full_backup()
        except Exception as e:
            print(f"[{datetime.now(IST)}] Error during backup: {e}")

# === Run Backup in Background Thread ===
def start_backup_scheduler():
    backup_thread = threading.Thread(target=run_daily_at, args=(dtime(3, 0),), daemon=True)
    backup_thread.start()
    print(f"[{datetime.now(IST)}] Backup scheduler started. Next run at 03:00 AM IST.")

if __name__ == '__main__':
    try:
        start_backup_scheduler()  # Start backup thread before running Flask
        app.run(host='0.0.0.0', debug=True, port=7000)
    except KeyboardInterrupt:
        print("Shutting down observers and backup thread...")
        shutdown_observers()