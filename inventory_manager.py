from product import Product
from supplier import Supplier
from order import Order

class HashMap:
    """Custom HashMap implementation for storing products"""
    
    def __init__(self, initial_capacity=16):
        self._capacity = initial_capacity
        self._size = 0
        self._buckets = [[] for _ in range(self._capacity)]
    
    def _hash(self, key):
        """Hash function to determine bucket index"""
        return hash(key) % self._capacity
    
    def _resize(self):
        """Resize the hash map when load factor exceeds 0.75"""
        old_buckets = self._buckets
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        
        for bucket in old_buckets:
            for key, value in bucket:
                self.put(key, value)
    
    def put(self, key, value):
        """Add or update a key-value pair"""
        if self._size / self._capacity > 0.75:
            self._resize()
        
        index = self._hash(key)
        bucket = self._buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        
        bucket.append((key, value))
        self._size += 1
    
    def get(self, key):
        """Retrieve value by key"""
        index = self._hash(key)
        bucket = self._buckets[index]
        
        for k, v in bucket:
            if k == key:
                return v
        return None
    
    def remove(self, key):
        """Remove a key-value pair"""
        index = self._hash(key)
        bucket = self._buckets[index]
        
        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self._size -= 1
                return True
        return False
    
    def contains(self, key):
        """Check if key exists"""
        return self.get(key) is not None
    
    def keys(self):
        """Get all keys"""
        result = []
        for bucket in self._buckets:
            for key, _ in bucket:
                result.append(key)
        return result
    
    def values(self):
        """Get all values"""
        result = []
        for bucket in self._buckets:
            for _, value in bucket:
                result.append(value)
        return result
    
    def items(self):
        """Get all key-value pairs"""
        result = []
        for bucket in self._buckets:
            for key, value in bucket:
                result.append((key, value))
        return result
    
    def size(self):
        """Get number of elements"""
        return self._size
    
    def is_empty(self):
        """Check if hash map is empty"""
        return self._size == 0


class PriorityQueue:
    """Custom Min-Heap Priority Queue implementation for orders"""
    
    def __init__(self):
        self._heap = []
    
    def _parent(self, index):
        """Get parent index"""
        return (index - 1) // 2
    
    def _left_child(self, index):
        """Get left child index"""
        return 2 * index + 1
    
    def _right_child(self, index):
        """Get right child index"""
        return 2 * index + 2
    
    def _swap(self, i, j):
        """Swap two elements"""
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]
    
    def _heapify_up(self, index):
        """Move element up to maintain heap property"""
        parent = self._parent(index)
        if index > 0 and self._heap[index] < self._heap[parent]:
            self._swap(index, parent)
            self._heapify_up(parent)
    
    def _heapify_down(self, index):
        """Move element down to maintain heap property"""
        smallest = index
        left = self._left_child(index)
        right = self._right_child(index)
        
        if left < len(self._heap) and self._heap[left] < self._heap[smallest]:
            smallest = left
        
        if right < len(self._heap) and self._heap[right] < self._heap[smallest]:
            smallest = right
        
        if smallest != index:
            self._swap(index, smallest)
            self._heapify_down(smallest)
    
    def enqueue(self, item):
        """Add item to priority queue"""
        self._heap.append(item)
        self._heapify_up(len(self._heap) - 1)
    
    def dequeue(self):
        """Remove and return highest priority item"""
        if self.is_empty():
            raise IndexError("Priority queue is empty")
        
        if len(self._heap) == 1:
            return self._heap.pop()
        
        root = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._heapify_down(0)
        return root
    
    def peek(self):
        """View highest priority item without removing"""
        if self.is_empty():
            raise IndexError("Priority queue is empty")
        return self._heap[0]
    
    def is_empty(self):
        """Check if queue is empty"""
        return len(self._heap) == 0
    
    def size(self):
        """Get number of items"""
        return len(self._heap)
    
    def to_list(self):
        """Get all items as list (not in priority order)"""
        return self._heap.copy()


class InventoryManager:
    """Main inventory management system"""
    
    def __init__(self):
        self._products = HashMap()  # Key: product_id, Value: Product
        self._suppliers = HashMap()  # Key: supplier_id, Value: Supplier
        self._orders = PriorityQueue()  # Priority queue of orders
    
    # Product Management
    def add_product(self, product):
        """Add a product to inventory"""
        if not isinstance(product, Product):
            raise TypeError("Must be a Product instance")
        if self._products.contains(product.product_id):
            raise ValueError(f"Product {product.product_id} already exists")
        self._products.put(product.product_id, product)
    
    def get_product(self, product_id):
        """Get product by ID"""
        return self._products.get(product_id)
    
    def update_product(self, product_id, **kwargs):
        """Update product attributes"""
        product = self._products.get(product_id)
        if not product:
            raise ValueError(f"Product {product_id} not found")
        
        for key, value in kwargs.items():
            if hasattr(product, key):
                setattr(product, f"_{key}", value)
    
    def remove_product(self, product_id):
        """Remove product from inventory"""
        return self._products.remove(product_id)
    
    def get_all_products(self):
        """Get all products"""
        return self._products.values()
    
    def get_low_stock_products(self):
        """Get products that need reordering"""
        low_stock = []
        for product in self._products.values():
            if product.needs_reorder():
                low_stock.append(product)
        return low_stock
    
    # Supplier Management
    def add_supplier(self, supplier):
        """Add a supplier"""
        if not isinstance(supplier, Supplier):
            raise TypeError("Must be a Supplier instance")
        if self._suppliers.contains(supplier.supplier_id):
            raise ValueError(f"Supplier {supplier.supplier_id} already exists")
        self._suppliers.put(supplier.supplier_id, supplier)
    
    def get_supplier(self, supplier_id):
        """Get supplier by ID"""
        return self._suppliers.get(supplier_id)
    
    def get_all_suppliers(self):
        """Get all suppliers"""
        return self._suppliers.values()
    
    def remove_supplier(self, supplier_id):
        """Remove supplier"""
        return self._suppliers.remove(supplier_id)
    
    # Order Management
    def create_order(self, product_id, quantity, priority=5):
        """Create a new order"""
        product = self._products.get(product_id)
        if not product:
            raise ValueError(f"Product {product_id} not found")
        
        order = Order(product_id, quantity, priority, product.supplier_id)
        self._orders.enqueue(order)
        return order
    
    def get_next_order(self):
        """Get the highest priority order"""
        if self._orders.is_empty():
            return None
        return self._orders.peek()
    
    def process_order(self):
        """Process (remove) the highest priority order"""
        if self._orders.is_empty():
            return None
        return self._orders.dequeue()
    
    def get_all_orders(self):
        """Get all pending orders"""
        return self._orders.to_list()
    
    def receive_order(self, order):
        """Mark order as received and update product stock"""
        product = self._products.get(order.product_id)
        if product:
            product.add_stock(order.quantity)
            order.status = "Received"
    
    # Sorting Algorithm: Insertion Sort
    def sort_products_by_name(self):
        """Sort products by name using insertion sort"""
        products_list = self._products.values()
        
        for i in range(1, len(products_list)):
            key = products_list[i]
            j = i - 1
            while j >= 0 and products_list[j].name.lower() > key.name.lower():
                products_list[j + 1] = products_list[j]
                j -= 1
            products_list[j + 1] = key
        
        return products_list
    
    def sort_products_by_price(self):
        """Sort products by price using insertion sort"""
        products_list = self._products.values()
        
        for i in range(1, len(products_list)):
            key = products_list[i]
            j = i - 1
            while j >= 0 and products_list[j].price > key.price:
                products_list[j + 1] = products_list[j]
                j -= 1
            products_list[j + 1] = key
        
        return products_list
    
    def sort_products_by_quantity(self):
        """Sort products by quantity using insertion sort"""
        products_list = self._products.values()
        
        for i in range(1, len(products_list)):
            key = products_list[i]
            j = i - 1
            while j >= 0 and products_list[j].quantity > key.quantity:
                products_list[j + 1] = products_list[j]
                j -= 1
            products_list[j + 1] = key
        
        return products_list
    
    # Search functionality
    def search_products_by_category(self, category):
        """Search products by category"""
        results = []
        for product in self._products.values():
            if product.category.lower() == category.lower():
                results.append(product)
        return results
    
    def search_products_by_name(self, name_query):
        """Search products by name (partial match)"""
        results = []
        query = name_query.lower()
        for product in self._products.values():
            if query in product.name.lower():
                results.append(product)
        return results
    
    # Statistics
    def get_total_inventory_value(self):
        """Calculate total value of inventory"""
        total = 0
        for product in self._products.values():
            total += product.price * product.quantity
        return total
    
    def get_inventory_count(self):
        """Get total number of products"""
        return self._products.size()
    
    def get_pending_orders_count(self):
        """Get number of pending orders"""
        return self._orders.size()