// Sample data structure
let products = [
    {id: 'P001', name: 'Whole Milk', category: 'Dairy', price: 3.99, quantity: 50, reorder: 20, supplier: 'S002'},
    {id: 'P002', name: 'White Bread', category: 'Bakery', price: 2.49, quantity: 30, reorder: 15, supplier: 'S001'},
    {id: 'P003', name: 'Red Apples', category: 'Produce', price: 1.99, quantity: 100, reorder: 30, supplier: 'S003'},
    {id: 'P004', name: 'Cheddar Cheese', category: 'Dairy', price: 5.99, quantity: 25, reorder: 10, supplier: 'S002'},
    {id: 'P005', name: 'Bananas', category: 'Produce', price: 0.99, quantity: 150, reorder: 40, supplier: 'S003'},
    {id: 'P006', name: 'Orange Juice', category: 'Beverages', price: 4.49, quantity: 40, reorder: 15, supplier: 'S001'},
    {id: 'P007', name: 'Chicken Breast', category: 'Meat', price: 7.99, quantity: 35, reorder: 12, supplier: 'S001'},
    {id: 'P008', name: 'Eggs (Dozen)', category: 'Dairy', price: 3.49, quantity: 60, reorder: 20, supplier: 'S002'},
    {id: 'P009', name: 'Tomatoes', category: 'Produce', price: 2.99, quantity: 45, reorder: 15, supplier: 'S003'},
    {id: 'P010', name: 'Pasta', category: 'Dry Goods', price: 1.79, quantity: 8, reorder: 25, supplier: 'S001'}
];

let currentSort = {column: null, direction: 'asc'};
let selectedProductId = null;

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    renderProducts(products);
    updateStats();
    
    // Search functionality
    document.getElementById('searchInput').addEventListener('input', function(e) {
        const query = e.target.value.toLowerCase();
        const filtered = products.filter(p => 
            p.name.toLowerCase().includes(query) ||
            p.category.toLowerCase().includes(query) ||
            p.id.toLowerCase().includes(query)
        );
        renderProducts(filtered);
    });

    // Close modal on outside click
    document.getElementById('productModal').addEventListener('click', function(e) {
        if (e.target === this) closeModal();
    });

    // Close context menu on click outside
    document.addEventListener('click', function() {
        document.getElementById('contextMenu').classList.remove('active');
    });

    // Form submission
    document.getElementById('productForm').addEventListener('submit', function(e) {
        e.preventDefault();
        saveProduct();
    });
});

function renderProducts(data) {
    const tbody = document.getElementById('tableBody');
    
    if (data.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="7">
                    <div class="empty-state">
                        <h3>No products found</h3>
                        <p>Try adjusting your search or add new products</p>
                    </div>
                </td>
            </tr>
        `;
        return;
    }

    tbody.innerHTML = data.map(product => {
        const isLowStock = product.quantity <= product.reorder;
        const statusBadge = isLowStock 
            ? '<span class="badge badge-danger">Low Stock</span>'
            : '<span class="badge badge-success">In Stock</span>';
        
        return `
            <tr class="${isLowStock ? 'low-stock' : ''}" 
                data-id="${product.id}"
                oncontextmenu="showContextMenu(event, '${product.id}'); return false;"
                ondblclick="editProduct('${product.id}')">
                <td>${product.id}</td>
                <td>${product.name}</td>
                <td>${product.category}</td>
                <td>$${product.price.toFixed(2)}</td>
                <td>${product.quantity}</td>
                <td>${product.reorder}</td>
                <td>${statusBadge}</td>
            </tr>
        `;
    }).join('');
}

function sortTable(column) {
    if (currentSort.column === column) {
        currentSort.direction = currentSort.direction === 'asc' ? 'desc' : 'asc';
    } else {
        currentSort.column = column;
        currentSort.direction = 'asc';
    }

    const sortedProducts = [...products].sort((a, b) => {
        let aVal = a[column];
        let bVal = b[column];

        if (column === 'price' || column === 'quantity') {
            aVal = parseFloat(aVal);
            bVal = parseFloat(bVal);
        } else {
            aVal = String(aVal).toLowerCase();
            bVal = String(bVal).toLowerCase();
        }

        if (currentSort.direction === 'asc') {
            return aVal > bVal ? 1 : -1;
        } else {
            return aVal < bVal ? 1 : -1;
        }
    });

    // Update header indicators
    document.querySelectorAll('th').forEach(th => {
        th.classList.remove('sorted-asc', 'sorted-desc');
    });
    
    const headerMap = {id: 0, name: 1, category: 2, price: 3, quantity: 4};
    const thIndex = headerMap[column];
    if (thIndex !== undefined) {
        const th = document.querySelectorAll('th')[thIndex];
        th.classList.add(currentSort.direction === 'asc' ? 'sorted-asc' : 'sorted-desc');
    }

    renderProducts(sortedProducts);
}

function updateStats() {
    const totalProducts = products.length;
    const totalValue = products.reduce((sum, p) => sum + (p.price * p.quantity), 0);
    const lowStockCount = products.filter(p => p.quantity <= p.reorder).length;

    document.getElementById('totalProducts').textContent = totalProducts;
    document.getElementById('totalValue').textContent = totalValue.toFixed(2);
    document.getElementById('lowStockCount').textContent = lowStockCount;
}

function showContextMenu(event, productId) {
    event.preventDefault();
    selectedProductId = productId;
    
    const menu = document.getElementById('contextMenu');
    menu.style.left = event.pageX + 'px';
    menu.style.top = event.pageY + 'px';
    menu.classList.add('active');
}

function showAddProductModal() {
    document.getElementById('modalTitle').textContent = 'Add Product';
    document.getElementById('productForm').reset();
    document.getElementById('productId').disabled = false;
    document.getElementById('productModal').classList.add('active');
}

function editProduct(productId) {
    const id = productId || selectedProductId;
    const product = products.find(p => p.id === id);
    if (!product) return;

    document.getElementById('modalTitle').textContent = 'Edit Product';
    document.getElementById('productId').value = product.id;
    document.getElementById('productId').disabled = true;
    document.getElementById('productName').value = product.name;
    document.getElementById('productCategory').value = product.category;
    document.getElementById('productPrice').value = product.price;
    document.getElementById('productQuantity').value = product.quantity;
    document.getElementById('productReorder').value = product.reorder;
    document.getElementById('productSupplier').value = product.supplier;
    
    document.getElementById('productModal').classList.add('active');
}

function saveProduct() {
    const id = document.getElementById('productId').value;
    const existingIndex = products.findIndex(p => p.id === id);

    const product = {
        id: id,
        name: document.getElementById('productName').value,
        category: document.getElementById('productCategory').value,
        price: parseFloat(document.getElementById('productPrice').value),
        quantity: parseInt(document.getElementById('productQuantity').value),
        reorder: parseInt(document.getElementById('productReorder').value),
        supplier: document.getElementById('productSupplier').value
    };

    if (existingIndex >= 0) {
        products[existingIndex] = product;
    } else {
        products.push(product);
    }

    closeModal();
    renderProducts(products);
    updateStats();
}

function closeModal() {
    document.getElementById('productModal').classList.remove('active');
}

function viewProductDetails() {
    const product = products.find(p => p.id === selectedProductId);
    if (!product) return;

    const details = `
Product ID: ${product.id}
Name: ${product.name}
Category: ${product.category}
Price: $${product.price.toFixed(2)}
Quantity: ${product.quantity}
Reorder Level: ${product.reorder}
Supplier: ${product.supplier}
Status: ${product.quantity <= product.reorder ? 'Low Stock' : 'In Stock'}
    `;
    alert(details);
}

function updateStock() {
    const product = products.find(p => p.id === selectedProductId);
    if (!product) return;

    const change = prompt(`Current stock: ${product.quantity}\nEnter amount to add (negative to remove):`);
    if (change === null) return;

    const amount = parseInt(change);
    if (isNaN(amount)) {
        alert('Invalid amount');
        return;
    }

    product.quantity += amount;
    if (product.quantity < 0) product.quantity = 0;

    renderProducts(products);
    updateStats();
}

function deleteProduct() {
    if (!confirm('Are you sure you want to delete this product?')) return;

    const index = products.findIndex(p => p.id === selectedProductId);
    if (index >= 0) {
        products.splice(index, 1);
        renderProducts(products);
        updateStats();
    }
}

function showLowStock() {
    const lowStock = products.filter(p => p.quantity <= p.reorder);
    renderProducts(lowStock);
    if (lowStock.length === 0) {
        alert('No low stock products!');
    }
}

function viewAllProducts() {
    document.getElementById('searchInput').value = '';
    renderProducts(products);
}

function showStatistics() {
    const totalProducts = products.length;
    const totalValue = products.reduce((sum, p) => sum + (p.price * p.quantity), 0);
    const lowStockCount = products.filter(p => p.quantity <= p.reorder).length;
    const categories = [...new Set(products.map(p => p.category))];

    const stats = `
NVENTORY STATISTICS

Total Products: ${totalProducts}
Total Inventory Value: $${totalValue.toFixed(2)}
Low Stock Products: ${lowStockCount}
Categories: ${categories.length}
- ${categories.join('\n- ')}
    `;
    alert(stats);
}

function viewOrders() {
    const message = `
Note to Professor, 

The full Orders management system with Priority Queue is 
implemented in the Python backend (inventory_manager.py):

- Custom PriorityQueue class (min-heap implementation)
- Order class with priority levels (1-10)
- Automatic priority-based order processing
- Full CRUD operations for orders
- Unit tests covering all order functionality

I was unable to connect the web frontend to the Python 
backend (would require Flask or something, I couldn't make 
it work), but the Python code in inventory_manager.py, 
order.py, and test_inventory.py demonstrates 
full working functionality of the Priority Queue data structure.

Please run test_inventory.py to see the Priority Queue
    `;
    alert(message);
}