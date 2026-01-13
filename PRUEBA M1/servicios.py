inventory = []
#Funcion para opcion 1
def addproduct(inventory, name, author, category, price, quantity):

   if len(name) > 20:
      print("It cannot be more than 20 characters")
      return False
   
   if len(author) > 20:
      print("It cannot be more than 20 characters")
      return False
   
   if len(category) > 20:
      print("It cannot be more than 20 characters")
      return False
   
   #for nos sirve para recorrer listas y diccionarios          
   for prod in inventory: 
      if prod["book"] == name and prod["author"] == author:
         print("this product is already in inventory")
         return False
      
   if price <= 0:
      print("enter a valid value")
      return False
   
   if quantity <= 0:
      print("enter a valid value")
      return False
      
   product = {
      "book": name,
      "author": author,
      "category": category,
      "price": price,
      "quantity": quantity
   }

   inventory.append(product)
   print("Product added correctly")
   return True 

def showinventory(inventory):
   if len(inventory) == 0:
         print("\nInventory is empty")
   else:
      print("\n------------- INVENTORY ----------------")
      for nom in inventory:
         print(f"\nBook:{nom['book']} | Author:{nom['author']} | Category:{nom['category']} | Price:{nom['price']} | Quantity:{nom['quantity']}")

def searchproduct(inventory, name):
   for product in inventory:
      if product["book"] == name:
         return product
   return None

def updateproduct(inventory, name, newprice=None, newquantity=None):
      
      name = name.lower()   

      for product in inventory:
         if product["book"].lower() == name:

               if newprice is not None:
                  product["price"] = newprice

               if newquantity is not None:
                  product["quantity"] = newquantity

               print("Product updated successfully.")
               return True

      print("The product does not exist in inventory.")
      return False

def removeproduct(inventory, name):

   name = name.lower()

   for i, product in enumerate(inventory):
      if product["book"].lower() == name:
            inventory.pop(i)
            print("Product disposed correctly.")
            return True

      print("The product does not exist in inventory.")
      return False


listrecordedsales = []

def recordedsales(listrecordedsales, customer, productsold, date, quantity_1):

   if len(customer) > 20:
      print("The customer name cannot be more than 20 characters")
      return False
            
   for prod1 in listrecordedsales: 
      if prod1["customer"] == customer:
         print("this customer is already in list")
         return False
      
   if len(date) > 10:
      print("enter a valid value")
      return False

   if quantity_1 <= 0:
      print("enter a valid value")
      return False

   customers = {
      "customer": customer,
      "productsold": productsold,
      "date": date,
      "quantity": quantity_1}
   
   listrecordedsales.append(customers)
   print("Customer added correctly")
   return True 
   