import csv

def save_csv(inventory, path):
    """
    Saves the list of dictionaries into a physical .csv file.
    Parameters:
        - inventory: list of products.
        - path: file name or path (example: 'data.csv').
    """
    # Safety validation: do not save empty files
    if not inventory:
        print("[!] Error: No data to save.")
        return False
    
    try:
        # Attempt to open file in write mode ('w')
        # newline='' prevents extra blank lines
        with open(path, 'w', newline='', encoding='utf-8') as f:
            # Define column names (header)
            fields = ["name", "price", "quantity"]
            writer = csv.DictWriter(f, fieldnames=fields)
            
            # Write the first row with titles
            writer.writeheader()
            # Write all dictionaries from the list
            writer.writerows(inventory)
            
        print(f"[+] Inventory successfully saved to: {path}")
        return True
        
    except (PermissionError, IOError) as e:
        # Capture permission errors
        print(f"[!] Writing error: {e}")
        return False

def load_csv(path):
    """
    Reads a CSV file and transforms it into a Python list.
    Returns: (product_list, error_count)
    """
    loaded_products = []
    row_errors = 0
    
    try:
        # Open file in read mode ('r')
        with open(path, 'r', encoding='utf-8') as f:
            # DictReader uses the first row (header) to create dictionaries for each line
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    # Data cleaning and validation process
                    name = row['name'].strip()      # Remove extra spaces
                    price = float(row['price'])     # Convert text to decimal
                    quantity = int(row['quantity']) # Convert text to integer
                    
                    # Business rule: no negative values
                    if price < 0 or quantity < 0: 
                        raise ValueError
                    
                    # If data is valid, add to the temporary list
                    loaded_products.append({
                        "name": name, 
                        "price": price, 
                        "quantity": quantity
                    })
                except (KeyError, ValueError, TypeError):
                    # If a column is missing or data is not numeric, skip the row
                    row_errors += 1
                    
        return loaded_products, row_errors
        
    except FileNotFoundError:
        # If the user tries to load something that doesn't exist
        print("[!] The file does not exist.")
        return None, 0
    except Exception as e:
        # Capture any other technical error (corrupt file, etc.)
        print(f"[!] Unexpected error while reading: {e}")
        return None, 0
