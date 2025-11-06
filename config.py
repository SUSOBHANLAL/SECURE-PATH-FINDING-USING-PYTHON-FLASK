# # config.py

class Config:
    MYSQL_HOST = "localhost"
    MYSQL_USER = "root"
    MYSQL_PASSWORD = "root"
    MYSQL_DATABASES = {
        "ameerpetmetro": "ameerpetmetro",
        "secondrabadmetro": "secondrabadmetro",
        "mgbsmetro": "mgbsmetro"
    }

    # config.py
    SHAPEFILE_PATHS = {
        "ameerpetmetro": r"E:\TUTEM DEVELOPMENT\ameerpet_mgbs_secondrabad_east_final index\ameerpet_final.gpkg",  # Verify this path exists
        "secondrabadmetro": r"E:\TUTEM DEVELOPMENT\ameerpet_mgbs_secondrabad_east_final index\secundrabadeast_final.gpkg",    # Verify this path exists
        "mgbsmetro": r"E:\TUTEM DEVELOPMENT\ameerpet_mgbs_secondrabad_east_final index\mgbs_final.gpkg"     # Replace with actual path
    }


# config.py

