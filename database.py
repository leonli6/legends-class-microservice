from pymongo import MongoClient
from bson.objectid import ObjectId
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client['legends_game']
heroes_collection = db['heroes']

def create_hero_record(username, hero_name, initial_class):
    """Creates a new level 1 hero in the database."""
    hero_data = {
        "username": username,
        "hero_name": hero_name,
        "total_level": 1,
        "xp": 0,
        "class_levels": {
            "Order": 1 if initial_class == "Order" else 0,
            "Chaos": 1 if initial_class == "Chaos" else 0,
            "Warrior": 1 if initial_class == "Warrior" else 0,
            "Mage": 1 if initial_class == "Mage" else 0
        },
        "hybrid_class": None,
        "is_hybrid": False
    }
    result = heroes_collection.insert_one(hero_data)
    return str(result.inserted_id)

def get_hero_record(hero_id):
    """Fetches a hero by their MongoDB ObjectId."""
    try:
        hero = heroes_collection.find_one({"_id": ObjectId(hero_id)})
        if hero:
            hero['_id'] = str(hero['_id'])
        return hero
    except Exception:
        return None

def update_hero_record(hero_id, update_fields):
    """Updates specific fields for a hero."""
    heroes_collection.update_one(
        {"_id": ObjectId(hero_id)}, 
        {"$set": update_fields}
    )
    return get_hero_record(hero_id)