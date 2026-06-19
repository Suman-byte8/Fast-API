import json
from pathlib import Path
from typing import List, Dict

DATA_FILE = Path(__file__).parent.parent.parent / "data" / "products.json"

def load_products() -> List[Dict]:      # it means that the function load_products() is defined to return a list of dictionaries List[Dict], where each dictionary represents a product. The function reads the product data from a JSON file located at DATA_FILE. If the file does not exist, it returns an empty list. Otherwise, it opens the file, reads its contents, and loads the JSON data into a Python list of dictionaries using json.load().
    if not DATA_FILE.exists():
        return {"products": []}
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)
    
def get_all_products() -> List[Dict]:
    return load_products()