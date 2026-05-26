import requests
import json

BASE_URL = "http://localhost:5000/inventory"
EXTERNAL_URL = "http://localhost:5000/external/search"

def display_menu():
    print("\n--- 📦 INVENTORY MANAGEMENT MENU ---")
    print("1. View Full Stock Directory")
    print("2. Find Stored Item details by ID")
    print("3. Query & Save Item from OpenFoodFacts Barcode")
    print("4. Add Custom Manual Item")
    print("5. Modify Item Parameters (Price/Stock)")
    print("6. Remove Product Record")
    print("7. Close System Application")

def main():
    while True:
        display_menu()
        choice = input("\nEnter choice index value (1-7): ").strip()
        
        try:
            if choice == "1":
                res = requests.get(BASE_URL)
                print(json.dumps(res.json(), indent=2))
                
            elif choice == "2":
                item_id = input("Enter stored product ID: ")
                res = requests.get(f"{BASE_URL}/{item_id}")
                print(json.dumps(res.json(), indent=2))
                
            elif choice == "3":
                barcode = input("Enter standard packaging barcode (e.g. 737628011241): ").strip()
                print("Contacting OpenFoodFacts system databases...")
                search_res = requests.get(f"{EXTERNAL_URL}/{barcode}")
                
                if search_res.status_code == 200:
                    prod = search_res.json()
                    print("\n🎉 Match Discovered online:")
                    print(f"Title: {prod['product_name']}\nBrand: {prod['brands']}")
                    
                    save = input("\nSave this item into local catalog tracking inventory array? (y/n): ").strip().lower()
                    if save == 'y':
                        price = input("Enter target floor pricing: ")
                        stock = input("Enter operational starting stock count: ")
                        prod['price'] = price
                        prod['stock'] = stock
                        
                        save_res = requests.post(BASE_URL, json=prod)
                        print(json.dumps(save_res.json(), indent=2))
                else:
                    print(search_res.json().get("error", "Error contacting system API"))
                    
            elif choice == "4":
                name = input("Product Name: ")
                brand = input("Brand details: ")
                price = input("Unit Retail Value: ")
                stock = input("On-Hand Inventory Volume: ")
                
                payload = {"product_name": name, "brands": brand, "price": price, "stock": stock}
                res = requests.post(BASE_URL, json=payload)
                print(json.dumps(res.json(), indent=2))
                
            elif choice == "5":
                item_id = input("Target Item ID modification index: ")
                price = input("Updated custom selling price (Leave blank to bypass): ")
                stock = input("Adjust tracking stock limits (Leave blank to bypass): ")
                
                payload = {}
                if price: payload["price"] = price
                if stock: payload["stock"] = stock
                
                res = requests.patch(f"{BASE_URL}/{item_id}", json=payload)
                print(json.dumps(res.json(), indent=2))
                
            elif choice == "6":
                item_id = input("Target Item ID for permanent removal: ")
                res = requests.delete(f"{BASE_URL}/{item_id}")
                print(json.dumps(res.json(), indent=2))
                
            elif choice == "7":
                print("Shutting down management hub systems... Goodbye!")
                break
            else:
                print("Invalid operational command option. Try again.")
        except Exception as err:
            print(f"Network processing transaction error: {str(err)}")

if __name__ == '__main__':
    main()
