import requests
from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated Database Storage (Mocking OpenFoodFacts schema)
inventory = [
    {
        "id": 1,
        "barcode": "0025439000109",
        "product_name": "Organic Almond Milk",
        "brands": "Silk",
        "ingredients_text": "Filtered water, almonds, cane sugar",
        "price": 3.99,
        "stock": 15
    }
]

# 1. READ ALL ITEMS
@app.route('/inventory', methods=['GET'])
def get_all_inventory():
    return jsonify(inventory), 200

# 2. READ SINGLE ITEM
@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_single_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if item:
        return jsonify(item), 200
    return jsonify({"error": f"Item with ID {item_id} not found"}), 404

# 3. CREATE NEW INVENTORY ITEM
@app.route('/inventory', methods=['POST'])
def add_inventory_item():
    data = request.get_json()
    if not data or 'product_name' not in data:
        return jsonify({"error": "Missing required field: product_name"}), 400
        
    new_id = max([i["id"] for i in inventory], default=0) + 1
    new_item = {
        "id": new_id,
        "barcode": data.get("barcode", "N/A"),
        "product_name": data["product_name"],
        "brands": data.get("brands", "Unknown Brand"),
        "ingredients_text": data.get("ingredients_text", "No ingredients listed"),
        "price": float(data.get("price", 0.0)),
        "stock": int(data.get("stock", 0))
    }
    inventory.append(new_item)
    return jsonify(new_item), 201

# 4. UPDATE AN ITEM (PATCH)
@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_inventory_item(item_id):
    data = request.get_json()
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
        
    if "price" in data:
        item["price"] = float(data["price"])
    if "stock" in data:
        item["stock"] = int(data["stock"])
    if "product_name" in data:
        item["product_name"] = data["product_name"]
        
    return jsonify(item), 200

# 5. DELETE AN ITEM
@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_inventory_item(item_id):
    global inventory
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
        
    inventory = [i for i in inventory if i["id"] != item_id]
    return jsonify({"message": f"Item {item_id} removed from inventory"}), 200

# 6. EXTERNAL API LINKAGE LAYER
@app.route('/external/search/<string:barcode>', methods=['GET'])
def search_external_product(barcode):
    # Live URL lookup targeting the real OpenFoodFacts open database endpoint [1, 2]
    url = f"https://openfoodfacts.org{barcode}.json"
    try:
        response = requests.get(url, headers={"User-Agent": "InventorySystemLab/1.0"})
        if response.status_code == 200:
            api_data = response.json()
            if api_data.get("status") == 1: # OpenFoodFacts signals match found with flag 1
                product_info = api_data["product"]
                return jsonify({
                    "barcode": barcode,
                    "product_name": product_info.get("product_name", "Unknown Item"),
                    "brands": product_info.get("brands", "Unknown Brand"),
                    "ingredients_text": product_info.get("ingredients_text", "No ingredients data available")
                }), 200
        return jsonify({"error": "Product barcode not found on OpenFoodFacts"}), 404
    except Exception as e:
        return jsonify({"error": f"Failed to connect to external service: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
