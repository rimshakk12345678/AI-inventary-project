    
# jewelry_shop_sdk.py

class JewelryGuardrails:
    """Defines guardrails for jewelry shop inventory operations."""
    
    @staticmethod
    def validate_item_exists(inventory, item_name):
        if item_name not in inventory:
            raise ValueError(f"Product '{item_name}' not found in inventory.")
    
    @staticmethod
    def validate_positive_quantity(quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be a positive number.")
    
    @staticmethod
    def validate_quantity_availability(inventory, item_name, quantity):
        if inventory[item_name]["quantity"] < quantity:
            raise ValueError(f"Not enough stock to remove {quantity} of '{item_name}'.")

    @staticmethod
    def validate_price(price):
        if price < 0:
            raise ValueError("Price can be negative.")
            

class ElectronicsInventoryAgent:
    """Represents the inventory agent for an jewelry shop."""
    
    def __init__(self):
        self.inventory = {}

    def add_product(self, product_name, quantity, price):
        """Add a new product or update if it already exists."""
        if product_name in self.inventory:
            print(f"Product '{product_name}' already exists. Use update to modify.")
        else:
            self.inventory[product_name] = {"quantity": quantity, "price": price}
            print(f"Product '{product_name}' added to inventory with quantity {quantity} and price {price}.")

    def remove_product(self, product_name, quantity):
        """Remove a specified quantity of a product from inventory."""
        JewelryGuardrails.validate_item_exists(self.inventory, product_name)
        JewelryGuardrails.validate_quantity_availability(self.inventory, product_name, quantity)
        JewelryGuardrails.validate_positive_quantity(quantity)

        self.inventory[product_name]["quantity"] -= quantity
        print(f"Removed {quantity} of '{product_name}'. {self.inventory[product_name]['quantity']} left.")
        
        if self.inventory[product_name]["quantity"] == 0:
            del self.inventory[product_name]
            print(f"'{product_name}' is out of stock and removed from inventory.")

    def update_product(self, product_name, quantity=None, price=None):
        """Update the quantity and/or price of an existing product."""
        JewelryGuardrails.validate_item_exists(self.inventory, product_name)
        
        if quantity is not None:
            JewelryGuardrails.validate_positive_quantity(quantity)
            self.inventory[product_name]["quantity"] = quantity
            print(f"Updated quantity of '{product_name}' to {quantity}.")
        
        if price is not None:
            JewelryGuardrails.validate_price(price)
            self.inventory[product_name]["price"] = price
            print(f"Updated price of '{product_name}' to {price}.")

    def get_inventory(self):
        """Fetch all products in inventory."""
        if not self.inventory:
            print("Inventory is empty.")
        else:
            for product, details in self.inventory.items():
                print(f"Product: {product}, Quantity: {details['quantity']}, Price: {details['price']}")
                
    def get_product_details(self, product_name):
        """Fetch details for a specific product."""
        if product_name not in self.inventory:
            print(f"Product '{product_name}' not found in inventory.")
        else:
            details = self.inventory[product_name]
            print(f"Product: {product_name}, Quantity: {details['quantity']}, Price: {details['price']}")

# The SDK class that integrates everything
class ElectronicsInventorySDK:
    def __init__(self):
        self.agent = ElectronicsInventoryAgent()

    def add_product(self, product_name, quantity, price):
        self.agent.add_product(product_name, quantity, price)

    def remove_product(self, product_name, quantity):
        self.agent.remove_product(product_name, quantity)

    def update_product(self, product_name, quantity=None, price=None):
        self.agent.update_product(product_name, quantity, price)

    def get_inventory(self):
        self.agent.get_inventory()

    def get_product_details(self, product_name):
        self.agent.get_product_details(product_name)

# Example Usage
if __name__ == "__main__": 
    sdk = ElectronicsInventorySDK()

    # Adding products to inventory (changed to shopping items)
    sdk.add_product('Shirt', 100, 1200)
    sdk.add_product('Shoes', 50, 3500)
    sdk.add_product('Bag', 200, 1800)
    sdk.add_product('Watch', 30, 5000)

    # Updating product details
    sdk.update_product('Shoes', price=3000)
    sdk.update_product('Shirt', quantity=150)

    # Removing products
    sdk.remove_product('Bag', 50)
    sdk.remove_product('Watch', 10)

    # Fetch inventory and product details
    sdk.get_inventory()
    sdk.get_product_details('Shirt')

