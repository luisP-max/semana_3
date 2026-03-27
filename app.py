from services import *
from files import save_csv, load_csv

def run_menu():
    """
    Main function that controls the application flow.
    Maintains the inventory state in memory while the program is running.
    """
    # Initialize the main list that will contain the product dictionaries
    inventory = []
    # Control variable for the loop
    continue_loop = True

    while continue_loop:
        # Visual Menu Interface
        print("\n" + "="*30)
        print("   INVENTORY SYSTEM")
        print("="*30)
        print("1. Add product\n2. Show inventory\n3. Search product")
        print("4. Update product\n5. Delete product\n6. View statistics")
        print("7. Save to CSV\n8. Load from CSV\n9. Exit")
        
        option = input("\nSelect an option (1-9): ")

        # Add Product
        if option == "1":
            try:
                name = input("Product name: ").strip()
                price = float(input("Price: "))
                quantity = int(input("Quantity: "))
                # Basic business validation
                if price < 0 or quantity < 0:
                    print("[!] Negative values are not allowed.")
                else:
                    add_product(inventory, name, price, quantity)
                    print(f"[+] '{name}' added successfully.")
            except ValueError:
                # Captures if the user enters letters in price or quantity
                print("[!] Error: Please enter valid numerical values.")

        # Show Data
        elif option == "2":
            show_inventory(inventory)

        # Search
        elif option == "3":
            name = input("Name to search: ")
            p = find_product(inventory, name)
            if p:
                print(f"-> Found: {p['name']} | Price: ${p['price']} | Stock: {p['quantity']}")
            else:
                print("[!] Product not found.")

        # Update with validation
        elif option == "4":
            name = input("Name of the product to update: ")
            try:
                n_p = input("New price (Press Enter to skip): ")
                n_c = input("New quantity (Press Enter to skip): ")
                
                # Conditional conversion: only converts to number if there is text
                n_p = float(n_p) if n_p else None
                n_c = int(n_c) if n_c else None
                
                if update_product(inventory, name, n_p, n_c):
                    print("[+] Product updated.")
                else:
                    print("[!] Product not found.")
            except ValueError:
                print("[!] Error in the entered data.")

        # Deletion
        elif option == "5":
            name = input("Name of the product to delete: ")
            if delete_product(inventory, name):
                print(f"[+] '{name}' deleted.")
            else:
                print("[!] Product not found.")

        # Statistics
        elif option == "6":
            stats = calculate_statistics(inventory)
            if stats:
                print("\n--- BUSINESS SUMMARY ---")
                print(f"• Total stock: {stats['units']} units")
                print(f"• Monetary value: ${stats['value']:.2f}")
                print(f"• Premium product: {stats['most_expensive']['name']} (${stats['most_expensive']['price']})")
                print(f"• Highest availability: {stats['highest_stock']['name']} ({stats['highest_stock']['quantity']} units)")
            else:
                print("[!] No data available to generate statistics.")

        # Task 4: Output Persistence
        elif option == "7":
            # Calls the files.py module to write the physical CSV
            save_csv(inventory, "inventory_data.csv")

        # Input Persistence (Load and Merge)
        elif option == "8":
            data, errors = load_csv("inventory_data.csv")
            if data is not None:
                confirm = input("Do you want to OVERWRITE the current inventory? (Y/N): ").upper()
                if confirm == "Y":
                    inventory = data # Total replacement
                    print("[+] Inventory replaced.")
                else:
                    # Merge Logic: looks for matches by name
                    for new_item in data:
                        existing = find_product(inventory, new_item["name"])
                        if existing:
                            # If exists: add quantity and update to file price
                            existing["quantity"] += new_item["quantity"]
                            existing["price"] = new_item["price"] 
                        else:
                            # If new: add to the list
                            inventory.append(new_item)
                    print("[+] Data merged successfully.")
                
                if errors > 0:
                    print(f"[!] Notice: {errors} corrupt rows in the file were skipped.")

        # Exit
        elif option == "9":
            print("Closing system... Goodbye!")
            continue_loop = False 

        else:
            print("[!] Invalid option. Please try again (1-9).")

# Script entry point
if __name__ == "__main__":
    run_menu()
