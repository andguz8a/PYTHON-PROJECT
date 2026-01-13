import csv
def savecsv(inventory, ruta, include_header=True):

    if not inventory:
        print("Inventory is empty, cannot be saved.")
        return False

    try:
        with open(ruta, mode="w", newline="", encoding="utf-8") as archivoinvent:
            campos = ["book", "author", "category", "price", "quantity"]
            writer = csv.DictWriter(archivoinvent, fieldnames=campos)

            if include_header:
                writer.writeheader()

            for product in inventory:
                writer.writerow(product)

        print(f"Inventory saved in: {ruta}")
        return True

    except PermissionError:
        print(f"You do not have permissions to write to the path: {ruta}")
        return False
    except Exception as e:
        print(f"Error saving file: {e}")
        return False
    
def readcsv(ruta):
    try:
        with open(ruta, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data = list(reader)

            if not data:
                print("CSV file is empty.")
                return []

            print("\n----- CSV INVENTORY -----")
            for product in data:
                print(f"Book: {product['book']} | Author: {product['author']} | Category: {product['category']} | Price: {product['price']} | Quantity: {product['quantity']}")
            
            return data

    except FileNotFoundError:
        print("File not found. Check the file name.")
        return []
    except Exception as e:
        print(f"Error reading the file: {e}")
        return []