import csv
from servicios import(
    addproduct,
    showinventory,
    searchproduct,
    updateproduct,
    removeproduct,
    recordedsales
)

from archivoinvent import(
    savecsv,
    readcsv
)
def showmenu():
    print("\n-------- MENU --------")
    print("1. Inventory management") 
    print("2. Sales registration and consultation")
    print("3. Reporting module")


def showmenu_1():
    print("\n-------- MENU --------")
    print("1. Register product") 
    print("2. Consult")
    print("3. Update")
    print("4. Remove product")
    print("5. Save csv")
    print("6. Return to main menu")

def showmenu_2():
    print("\n-------- MENU --------")
    print("1. Record sales") 
    print("2. validate stock")
    print("3. Return to main menu")



def main():

    inventory = []

    menu = True

    while menu:

        showmenu()

        option = input("\nenter a valid option: ").strip()

        if option == "1":

            flagmenu = True

            while flagmenu:

                showmenu_1 ()
                option_1 = input("\nenter a valid option: ").strip()

                if option_1 == "1":
                    retrmenu = True
                    while retrmenu:

                        flagproduct = True
                        flagauthor = True
                        flagcategory = True
                        flagprice = True
                        flagquantity = True

                        while flagproduct:

                            name = input("enter the book name: ").strip()
                        
                            if len(name) > 20:
                                print("enter a valid value")
                                continue
                            elif len(name) == 0:
                                print("enter a valid value")
                                continue
                            flagproduct = False

                        while flagauthor:

                            author = input("enter the author name: ")
                        
                            if len(author) > 20:
                                print("enter a valid value")
                                continue
                            elif len(author) == 0:
                                print("enter a valid value")
                                continue
                            flagauthor = False

                        while flagcategory:

                            category = input("enter the category name: ") 
                        
                            if len(category) > 20:
                                print("enter a valid value")
                                continue
                            elif len(category) == 0:
                                print("enter a valid value")
                                continue
                            flagcategory = False
                        
                        while flagprice:
                            try:
                                price = float(input("enter the price of the product: "))
                                if price <= 0:
                                    print("enter a valid value")
                                    continue
                                flagprice = False
                            except ValueError:
                                print("enter a valid value")
                                continue
                        
                        while flagquantity:
                            try:
                                quantity = int(input("enter the product quaintity: "))
                                if quantity <= 0:
                                    print("enter a valid value")
                                    continue
                                flagquantity = False
                            except ValueError:
                                print("enter a valid value")
                                continue
                        
                        success = addproduct(inventory, name, author, category, price, quantity)
                        if not success:
                            continue

                        flagrepeat = True
                        while flagrepeat:
                            print("y for yes / n for not")
                            repeat = input("¿Do you want to add another product (y/n): ").lower()

                            if repeat == "y":
                                flagrepeat = False
                                continue  

                            elif repeat == "n":
                                flagrepeat = False
                                retrmenu = False
                                break  

                            else:
                                print("enter a valid option")
                                continue
                
                elif option_1 == "2":
                    showinventory(inventory)
                    continue

                elif option_1 == "3":
                
                    flagupdateinvent = True

                    while flagupdateinvent:

                        searchname = input("Enter the name of the product to update: ").strip()

                        if len(searchname) == 0:
                            print("Enter a valid name.")
                            continue

                        update_product = searchproduct(inventory, searchname.lower())

                        if update_product is None:
                            print("product not found")
                            seguir = input("¿Do you want to try again? (y/n): ").lower()
                            if seguir == "y":
                                continue
                            elif seguir == "n":
                                break
                            else:
                                print("Enter y for yes or n for no")
                                continue

                        print("\nProduct found:")
                        print(f"\nBook:{update_product['book']} | Author:{update_product['author']} | Category:{update_product['category']} | Price:{update_product['price']} | Quantity:{update_product['quantity']}")

                        
                        flagupdateprice = True
                        newprice = None

                        while flagupdateprice:
                            optionprice = input("¿Do you want to update the price? (y/n): ").lower()
                            if optionprice == "y":
                                try:
                                    newprice = float(input("Enter the new price: "))
                                    if newprice <= 0:
                                        print("Invalid price.")
                                        continue
                                    flagupdateprice = False
                                except ValueError:
                                    print("Enter a valid numeric value.")
                                    continue
                            elif optionprice == "n":
                                flagupdateprice = False
                            else:
                                print("Enter y for yes or n for no")

                        flagupdatequantity = True
                        newquantity = None

                        while flagupdatequantity:
                            optionquantity = input("¿Do you want to update the quantity? (y/n): ").lower()
                            if optionquantity == "y":
                                try:
                                    newquantity = int(input("Enter the new quantity:  "))
                                    if newquantity <= 0:
                                        print("Invalid quantity.")
                                        continue
                                    flagupdatequantity = False
                                except ValueError:
                                    print("Enter a valid numeric value.")
                                    continue
                            elif optionquantity == "n":
                                flagupdatequantity = False
                            else:
                                print("Enter y for yes or n for no")
                                continue

                        updateproduct(
                            inventory,
                            searchname,
                            newprice=newprice,
                            newquantity=newquantity
                        )

                        repeat = input("\n¿Do you want to update another product? (y/n): ").lower()
                        if repeat == "y":
                            continue
                        elif repeat == "n":
                            flagupdateinvent = False   
                        else:
                            print("Enter y for yes or n for no")
                            continue
                
                elif option_1 == "4":

                    flagremoveproduct = True

                    while flagremoveproduct:

                        remove_product = input("Enter the name of the product to delete: ").strip()

                        if len(remove_product) == 0:
                            print("Please enter a valid name.")
                            continue

                        product = searchproduct(inventory, remove_product.lower())

                        if product is None:
                            print("Product not found.")
                            retry = input("¿Do you want to try again? (y/n): ").lower()
                            if retry == "y":
                                continue
                            elif retry ==  "n":
                                break
                            else:
                                print("Enter y for yes or n for no, try again")
                                continue

                        print("\nProduct found:")
                        print(f"\nBook:{product['book']} | Author:{product['author']} | Category:{product['category']} | Price:{product['price']} | Quantity:{product['quantity']}")

                        confirm = input("¿Do you confirm removing this product? (y/n): ").lower()

                        if confirm == "y":

                            remove = removeproduct(inventory, remove_product)

                            if not remove:
                                continue
                        elif confirm == "n":
                            print("Elimination cancelled.")
                            flagremoveproduct = False
                            
                        else:
                            print("Enter y for yes or n for no")
                            continue

                        flagrepeat_1 = True

                        while flagrepeat_1:
                            repeat_1 = input("\n¿Do you want to delete another product? (y/n): ").lower()
                            if repeat_1 == "y":
                                break
                            elif repeat_1 == "n":
                                flagrepeat_1 = False
                                flagremoveproduct = False
                                break
                            else:
                                print("\nEnter y for yes or n for no, try again")
                                continue
                            
                elif option_1 == "5":
                    if not inventory:
                        print("There are no products to store.")
                        continue

                    ruta = input("Enter the name of the CSV file to save:").strip()
                    if len(ruta) == 0:
                        print("Invalid file name.")
                        continue

                    if not ruta.endswith(".csv"):
                        ruta += ".csv"

                    savecsv(inventory, ruta)
                
                elif option_1 == "6":
                    print("returning to the main menu")
                    flagmenu = False
                
                else:
                    print("\nPlease enter a valid option")
        
        elif option == "2":

            listrecordedsales = []

            flagmenu_2 = True

            while flagmenu_2:

                showmenu_2()
                option_2 = input("\nEnter valid option: ").strip()

                if option_2 == "1":
                    
                    retmenu_2 = True

                    while retmenu_2:

                        flagcustomer = True
                        flagproductsold = True
                        flagdate = True
                        flagprice = True
                        flagquantity = True

                        while flagcustomer:

                            customer = input("enter the customer name: ").strip()
                        
                            if len(customer) > 20:
                                print("enter a valid value")
                                continue
                            elif len(customer) == 0:
                                print("enter a valid value")
                                continue
                            flagcustomer = False

                        while flagproductsold:

                            productsold = input("enter the product sold: ")
                        
                            if len(productsold) > 20:
                                print("enter a valid value")
                                continue
                            elif len(productsold) == 0:
                                print("enter a valid value")
                                continue
                            flagproductsold = False

                        
                        while flagdate:

                            date = input("enter the purchase date: ")
                        
                            if len(date) > 20:
                                print("enter a valid value")
                                continue
                            elif len(date) == 0:
                                print("enter a valid value")
                                continue
                            flagdate = False
                        
                        while flagquantity:
                            try:
                                quantity_1 = int(input("enter the product quaintity: "))
                                if quantity_1 <= 0:
                                    print("enter a valid value")
                                    continue
                                flagquantity = False
                            except ValueError:
                                print("enter a valid value")
                                continue
                        
                        success_1 = recordedsales(listrecordedsales, customer, productsold, date, quantity_1)
                        if not success_1:
                            continue

                        flagrepeatcust = True
                        while flagrepeatcust:
                            print("y for yes / n for not")
                            repeat_2 = input("¿Do you want to add another customer (y/n): ").lower()

                            if repeat_2 == "y":
                                flagrepeatcust = False
                                continue  

                            elif repeat_2 == "n":
                                flagrepeatcust = False
                                retmenu_2 = False
                                break  

                            else:
                                print("enter a valid option")
                                continue

                elif option_2 == "2":
                    print("\n--- Reading CSV Inventory ---")
                    ruta = input("Enter the name of the CSV file: ").strip()

                    if not ruta.endswith(".csv"):
                        ruta += ".csv"

                    readcsv(ruta)
                    
                elif option_2 == "3":
                    print("Returning to main menu...")
                    break
main()
 