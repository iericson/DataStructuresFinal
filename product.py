class Product:
    """Represents a product in the supermarket inventory"""
    
    def __init__(self, product_id, name, category, price, quantity, reorder_level, supplier_id):
        """
        Initialize a Product
        
        Args:
            product_id (str): Unique identifier for the product
            name (str): Product name
            category (str): Product category (e.g., 'Dairy', 'Produce')
            price (float): Price per unit
            quantity (int): Current stock quantity
            reorder_level (int): Minimum quantity before reordering
            supplier_id (str): ID of the supplier
        """
        self._product_id = product_id
        self._name = name
        self._category = category
        self._price = price
        self._quantity = quantity
        self._reorder_level = reorder_level
        self._supplier_id = supplier_id
    
    # Getters
    @property
    def product_id(self):
        return self._product_id
    
    @property
    def name(self):
        return self._name
    
    @property
    def category(self):
        return self._category
    
    @property
    def price(self):
        return self._price
    
    @property
    def quantity(self):
        return self._quantity
    
    @property
    def reorder_level(self):
        return self._reorder_level
    
    @property
    def supplier_id(self):
        return self._supplier_id
    
    # Setters
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value
    
    @quantity.setter
    def quantity(self, value):
        if value < 0:
            raise ValueError("Quantity cannot be negative")
        self._quantity = value
    
    @reorder_level.setter
    def reorder_level(self, value):
        if value < 0:
            raise ValueError("Reorder level cannot be negative")
        self._reorder_level = value
    
    def needs_reorder(self):
        """Check if product needs to be reordered"""
        return self._quantity <= self._reorder_level
    
    def add_stock(self, amount):
        """Add stock to the product"""
        if amount < 0:
            raise ValueError("Cannot add negative stock")
        self._quantity += amount
    
    def remove_stock(self, amount):
        """Remove stock from the product"""
        if amount < 0:
            raise ValueError("Cannot remove negative stock")
        if amount > self._quantity:
            raise ValueError("Insufficient stock")
        self._quantity -= amount
    
    def __str__(self):
        return f"Product({self._product_id}, {self._name}, ${self._price:.2f}, Qty: {self._quantity})"
    
    def __repr__(self):
        return self.__str__()
    
    def to_dict(self):
        """Convert product to dictionary"""
        return {
            'product_id': self._product_id,
            'name': self._name,
            'category': self._category,
            'price': self._price,
            'quantity': self._quantity,
            'reorder_level': self._reorder_level,
            'supplier_id': self._supplier_id
        }