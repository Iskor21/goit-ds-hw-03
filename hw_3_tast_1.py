from pymongo import MongoClient
from pymongo.server_api import ServerApi
from pymongo.errors import PyMongoError

# Підключення до MongoDB Atlas (або локального екземпляра)
uri = "mongodb+srv://iskoropad922_db_user:lCxLNYyfKHkvjzaL@hw3.vcefttl.mongodb.net/?appName=hw3"
client = MongoClient(uri, server_api=ServerApi('1'))

db = client.book
collection = db.cats

# ------------------ READ ------------------

def read_all_cats():
    """Вивести всі записи з колекції"""
    try:
        for cat in collection.find():
            print(cat)
    except PyMongoError as e:
        print("Помилка при читанні:", e)

def read_cat_by_name(name):
    """Знайти кота за ім'ям"""
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(cat)
        else:
            print(f"Кота з ім'ям {name} не знайдено.")
    except PyMongoError as e:
        print("Помилка при пошуку:", e)

# ------------------ UPDATE ------------------

def update_cat_age(name, new_age):
    """Оновити вік кота за ім'ям"""
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        print("Modified count:", result.modified_count)
    except PyMongoError as e:
        print("Помилка при оновленні віку:", e)

def add_feature_to_cat(name, new_feature):
    """Додати нову характеристику до списку features кота"""
    try:
        result = collection.update_one({"name": name}, {"$push": {"features": new_feature}})
        print("Modified count:", result.modified_count)
    except PyMongoError as e:
        print("Помилка при оновленні характеристик:", e)

# ------------------ DELETE ------------------

def delete_cat_by_name(name):
    """Видалити кота за ім'ям"""
    try:
        result = collection.delete_one({"name": name})
        print("Deleted count:", result.deleted_count)
    except PyMongoError as e:
        print("Помилка при видаленні:", e)

def delete_all_cats():
    """Видалити всі записи з колекції"""
    try:
        result = collection.delete_many({})
        print("Deleted count:", result.deleted_count)
    except PyMongoError as e:
        print("Помилка при масовому видаленні:", e)

# ------------------ Тест ------------------

if __name__ == "__main__":
    print("=== Всі коти ===")
    read_all_cats()

    print("\n=== Пошук кота ===")
    read_cat_by_name("barsik")

    print("\n=== Оновлення віку ===")
    update_cat_age("barsik", 5)

    print("\n=== Додавання характеристики ===")
    add_feature_to_cat("barsik", "любить спати на дивані")

    print("\n=== Видалення кота ===")
    delete_cat_by_name("Liza")

    print("\n=== Видалення всіх котів ===")
    delete_all_cats()

    client.close()
