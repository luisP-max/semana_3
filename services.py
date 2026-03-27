def add_product(inventory, name, price, quantity):
    """
    Creates a new product dictionary and inserts it into the list.
    Ensures data has the correct format (string, float, integer).
    """
    inventory.append({
        "name": str(name),
        "price": float(price),
        "quantity": int(quantity)
    })

def show_inventory(inventory):
    """
    Iterates through the list and generates a visual table in the console.
    Uses f-strings with alignment (< for left, > for right) for an organized look.
    """
    if not inventory:
        print("\n[!] The inventory is empty.")
        return
    
    # Table header with fixed widths
    print(f"\n{'NAME':<20} | {'PRICE':<10} | {'STOCK':<10}")
    print("-" * 45)
    
    for p in inventory:
        # :>8.2f formats the price with 2 decimals and aligns it to the right
        print(f"{p['name']:<20} | ${p['price']:>8.2f} | {p['quantity']:>10}")

def find_product(inventory, name):
    """
    Searches for a product ignoring case sensitivity (.lower()).
    Returns the complete dictionary if found, or None if it doesn't exist.
    """
    for p in inventory:
        if p["name"].lower() == name.lower():
            return p
    return None

def update_product(inventory, name, new_price=None, new_quantity=None):
    """
    First searches for the product; if it exists, modifies only the values 
    provided by the user (avoids overwriting with None).
    """
    p = find_product(inventory, name)
    if p:
        # Only updates if the parameter is not null
        if new_price is not None: p["price"] = float(new_price)
        if new_quantity is not None: p["quantity"] = int(new_quantity)
        return True
    return False

def delete_product(inventory, name):
    """
    Locates the exact object in the list and removes it.
    Returns True if the deletion was successful.
    """
    p = find_product(inventory, name)
    if p:
        inventory.remove(p)
        return True
    return False

def calculate_statistics(inventory):
    """
    Generates a business report using high-level functions.
    """
    if not inventory: return None

    # Anonymous function (lambda) to calculate the monetary value of a single product
    get_subtotal = lambda p: p["price"] * p["quantity"]
    
    # sum() with generators to obtain totals efficiently
    total_units = sum(p["quantity"] for p in inventory)
    total_value = sum(get_subtotal(p) for p in inventory)
    
    # max() looks for the highest element based on the key provided
    most_expensive = max(inventory, key=lambda p: p["price"])
    highest_stock = max(inventory, key=lambda p: p["quantity"])

    # Returns a dictionary with all processed metrics
    return {
        "units": total_units,
        "value": total_value,
        "most_expensive": most_expensive,
        "highest_stock": highest_stock
    }
