from faker import Faker
import pandas as pd
import random, os, re

fake = Faker("en_IN")
random.seed(42)

os.makedirs("data", exist_ok=True)

NUM_CUSTOMERS = 5000
NUM_PRODUCTS = 2000
NUM_SUPPLIERS = 150
NUM_ORDERS = 12000
NUM_REVIEWS = 8000
NUM_WAREHOUSES = 10

CITY_STATE = {
    "Chennai":"Tamil Nadu",
    "Coimbatore":"Tamil Nadu",
    "Madurai":"Tamil Nadu",
    "Bangalore":"Karnataka",
    "Mysore":"Karnataka",
    "Hyderabad":"Telangana",
    "Warangal":"Telangana",
    "Mumbai":"Maharashtra",
    "Pune":"Maharashtra",
    "Nagpur":"Maharashtra",
    "Delhi":"Delhi",
    "Kolkata":"West Bengal",
    "Ahmedabad":"Gujarat",
    "Jaipur":"Rajasthan",
    "Lucknow":"Uttar Pradesh",
    "Kochi":"Kerala",
    "Visakhapatnam":"Andhra Pradesh",
    "Indore":"Madhya Pradesh"
}

CITY_PINCODE = {
    "Chennai":600001,
    "Coimbatore":641001,
    "Madurai":625001,
    "Bangalore":560001,
    "Mysore":570001,
    "Hyderabad":500001,
    "Warangal":506002,
    "Mumbai":400001,
    "Pune":411001,
    "Nagpur":440001,
    "Delhi":110001,
    "Kolkata":700001,
    "Ahmedabad":380001,
    "Jaipur":302001,
    "Lucknow":226001,
    "Kochi":682001,
    "Visakhapatnam":530001,
    "Indore":452001
}

def clean_text(text):
    if pd.isna(text):
        return text
    text = str(text)
    text = re.sub(r'[\n\r\t]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

print("Generating complete dataset with all fixes...\n")

# Categories
categories = ["Electronics","Fashion","Books","Home","Sports","Beauty","Furniture","Toys","Automotive","Groceries"]
pd.DataFrame({
    "CategoryID": range(1,11),
    "CategoryName": categories,
    "Description": [f"{c} products" for c in categories]
}).to_csv("data/categories.csv", index=False)
print("✓ Categories generated")

# Suppliers
suppliers=[]
for i in range(1,NUM_SUPPLIERS+1):
    suppliers.append([
    i,
    fake.company()+" Pvt Ltd",
    fake.name(),
    f"{random.choice([6,7,8,9])}{random.randint(100000000,999999999)}",
    fake.company_email()
])
suppliers_df=pd.DataFrame(suppliers,columns=["SupplierID","SupplierName","ContactPerson","Phone","Email"])
suppliers_df.to_csv("data/suppliers.csv",index=False)
print("✓ Suppliers generated")

# Customers
customers=[]
for i in range(1,NUM_CUSTOMERS+1):
    customers.append([i,fake.first_name(),fake.last_name(),fake.email(),
                      f"{random.choice([6,7,8,9])}{random.randint(100000000,999999999)}",
                      random.choice(["Male","Female"]),
                      fake.date_of_birth(minimum_age=18,maximum_age=70),
                      fake.date_between(start_date="-3y",end_date="today")])
customers_df=pd.DataFrame(customers,columns=["CustomerID","FirstName","LastName","Email","Phone","Gender","DOB","CreatedAt"])
customers_df.to_csv("data/customers.csv",index=False)
print("✓ Customers generated")

addresses=[]
address_id = 1
addresses_per_customer = random.choices([1, 2, 3], weights=[60, 30, 10], k=NUM_CUSTOMERS)

for customer_id in range(1, NUM_CUSTOMERS + 1):
    num_addresses = addresses_per_customer[customer_id - 1]
    for _ in range(num_addresses):
        city = random.choice(list(CITY_STATE.keys()))
        state = CITY_STATE[city]
        pincode = CITY_PINCODE[city] + random.randint(0, 999)
        
        addresses.append([
            address_id,
            customer_id,
            clean_text(fake.street_address()),  # CLEANED TEXT
            city,
            state,
            "India",
            pincode
        ])
        address_id += 1

addresses_df = pd.DataFrame(addresses, columns=["AddressID","CustomerID","AddressLine","City","State","Country","Pincode"])
addresses_df.to_csv("data/addresses.csv", index=False)
print(f"✓ Addresses generated ({len(addresses_df)} total)")

# Products
products=[]
for i in range(1,NUM_PRODUCTS+1):
    products.append([i,random.randint(1,10),random.randint(1,NUM_SUPPLIERS),
                     fake.word().title()+" Product",
                     round(random.uniform(100,50000),2),
                     random.randint(20,1000),"Active"])
products_df=pd.DataFrame(products,columns=["ProductID","CategoryID","SupplierID","ProductName","Price","StockQuantity","Status"])
products_df.to_csv("data/products.csv",index=False)
print("✓ Products generated")

# Warehouses
warehouses=[]
for i in range(1,NUM_WAREHOUSES+1):
    city = random.choice(list(CITY_STATE.keys()))
    state = CITY_STATE[city]
    warehouses.append([i, f"Warehouse_{i}", city, state])

warehouses_df = pd.DataFrame(warehouses, columns=["WarehouseID","WarehouseName","City","State"])
warehouses_df.to_csv("data/warehouses.csv", index=False)
print("✓ Warehouses generated")

inventory=[]
inventory_id = 1

for product_id in range(1, NUM_PRODUCTS + 1):
    num_warehouses = random.randint(2, 3)
    selected_warehouses = random.sample(range(1, NUM_WAREHOUSES + 1), num_warehouses)
    
    for warehouse_id in selected_warehouses:
        inventory.append([
            inventory_id,
            warehouse_id,
            product_id,
            random.randint(50, 5000),
            random.randint(20, 100)
        ])
        inventory_id += 1

pd.DataFrame(inventory, columns=["InventoryID","WarehouseID","ProductID","AvailableStock","ReorderLevel"]).to_csv("data/inventory.csv", index=False)
print(f"✓ Inventory generated ({inventory_id-1} total)")

# Cart
cart=[]
for i in range(1,4001):
    cart.append([i,random.randint(1,NUM_CUSTOMERS),fake.date_between(start_date="-1y",end_date="today")])
pd.DataFrame(cart,columns=["CartID","CustomerID","CreatedDate"]).to_csv("data/cart.csv", index=False)
print("✓ Cart generated")

cart_items=[]
cart_item_id = 1
for cart_id in range(1, 4001):
    num_items = random.randint(1, 5)
    for _ in range(num_items):
        product_id = random.randint(1, NUM_PRODUCTS)
        quantity = random.randint(1, 5)
        cart_items.append([cart_item_id, cart_id, product_id, quantity])
        cart_item_id += 1

pd.DataFrame(cart_items, columns=["CartItemID","CartID","ProductID","Quantity"]).to_csv("data/cart_items.csv", index=False)
print(f"✓ CartItems generated ({cart_item_id-1} total)")

# Orders
orders=[]
statuses=["Delivered","Shipped","Pending","Cancelled"]
for i in range(1,NUM_ORDERS+1):
    orders.append([i,random.randint(1,NUM_CUSTOMERS),
                  fake.date_between(start_date="-2y",end_date="today"),
                  random.choices(statuses,weights=[75,12,8,5])[0],0])
orders_df=pd.DataFrame(orders,columns=["OrderID","CustomerID","OrderDate","OrderStatus","TotalAmount"])

price_map=dict(zip(products_df["ProductID"],products_df["Price"]))

# OrderItems
order_items=[]
totals={}
oid=1
for order_id in range(1,NUM_ORDERS+1):
    total=0
    for _ in range(random.randint(1,4)):
        pid=random.randint(1,NUM_PRODUCTS)
        qty=random.randint(1,5)
        price=price_map[pid]
        total += qty*price
        order_items.append([oid,order_id,pid,qty,price])
        oid+=1
    totals[order_id]=round(total,2)

pd.DataFrame(order_items,columns=["OrderItemID","OrderID","ProductID","Quantity","UnitPrice"]).to_csv("data/order_items.csv", index=False)

orders_df["TotalAmount"]=orders_df["OrderID"].map(totals)
orders_df.to_csv("data/orders.csv", index=False)
print("✓ Orders generated")

payments=[]
payment_id = 1
methods=["UPI","Credit Card","Debit Card","Net Banking","COD"]
for order_id, total in totals.items():
    payments.append([
        payment_id,
        order_id,
        fake.date_between(start_date="-2y", end_date="today"),
        total,
        random.choice(methods),
        random.choice(["Paid", "Pending"])
    ])
    payment_id += 1

pd.DataFrame(payments, columns=["PaymentID","OrderID","PaymentDate","AmountPaid","PaymentMethod","PaymentStatus"]).to_csv("data/payments.csv", index=False)
print(f"✓ Payments generated ({payment_id-1} total)")

shipping=[]
shipping_id = 1
for order_id in range(1, NUM_ORDERS + 1):
    shipping.append([
        shipping_id,
        order_id,
        fake.date_between(start_date="-2y", end_date="today"),
        fake.date_between(start_date="today", end_date="+15d"),
        random.choice(["Delivered", "In Transit", "Pending"])
    ])
    shipping_id += 1

pd.DataFrame(shipping, columns=["ShippingID","OrderID","ShippingDate","DeliveryDate","Status"]).to_csv("data/shipping.csv", index=False)
print(f"✓ Shipping generated ({shipping_id-1} total)")

# Reviews
reviews=[]
for i in range(1,NUM_REVIEWS+1):
    reviews.append([i,random.randint(1,NUM_CUSTOMERS),random.randint(1,NUM_PRODUCTS),
                   random.randint(1,5), clean_text(fake.sentence())])
pd.DataFrame(reviews,columns=["ReviewID","CustomerID","ProductID","Rating","Comment"]).to_csv("data/reviews.csv", index=False)
print("✓ Reviews generated")

# Returns
returns=[]
return_id = 1
for i in range(1, 1201):
    order_id = random.randint(1, NUM_ORDERS)
    product_id = random.randint(1, NUM_PRODUCTS)
    returns.append([
        return_id,
        order_id,
        product_id,
        random.choice(["Damaged", "Wrong Item", "Not Needed"]),
        fake.date_between(start_date="-1y", end_date="today")
    ])
    return_id += 1

pd.DataFrame(returns, columns=["ReturnID","OrderID","ProductID","Reason","ReturnDate"]).to_csv("data/returns.csv", index=False)
print("✓ Returns generated")

# ===== VALIDATION =====
print("\n" + "="*50)
print("VALIDATING DATA INTEGRITY")
print("="*50)

# Load all datasets for validation
customers_check = pd.read_csv("data/customers.csv")
addresses_check = pd.read_csv("data/addresses.csv")
products_check = pd.read_csv("data/products.csv")
categories_check = pd.read_csv("data/categories.csv")
suppliers_check = pd.read_csv("data/suppliers.csv")
warehouses_check = pd.read_csv("data/warehouses.csv")
inventory_check = pd.read_csv("data/inventory.csv")
carts_check = pd.read_csv("data/cart.csv")
cart_items_check = pd.read_csv("data/cart_items.csv")
orders_check = pd.read_csv("data/orders.csv")
order_items_check = pd.read_csv("data/order_items.csv")
payments_check = pd.read_csv("data/payments.csv")
shipping_check = pd.read_csv("data/shipping.csv")
reviews_check = pd.read_csv("data/reviews.csv")
returns_check = pd.read_csv("data/returns.csv")

# Check for duplicate primary keys
try:
    assert len(customers_check) == len(customers_check["CustomerID"].unique()), "❌ Duplicate CustomerID!"
    assert len(addresses_check) == len(addresses_check["AddressID"].unique()), "❌ Duplicate AddressID!"
    assert len(products_check) == len(products_check["ProductID"].unique()), "❌ Duplicate ProductID!"
    assert len(orders_check) == len(orders_check["OrderID"].unique()), "❌ Duplicate OrderID!"
    assert len(payments_check) == len(payments_check["PaymentID"].unique()), "❌ Duplicate PaymentID!"
    assert len(shipping_check) == len(shipping_check["ShippingID"].unique()), "❌ Duplicate ShippingID!"
    print("✓ All primary keys are UNIQUE")
except AssertionError as e:
    print(f"✗ {e}")

# Check foreign key constraints
valid_customers = set(customers_check["CustomerID"])
valid_products = set(products_check["ProductID"])
valid_categories = set(categories_check["CategoryID"])
valid_suppliers = set(suppliers_check["SupplierID"])
valid_warehouses = set(warehouses_check["WarehouseID"])
valid_orders = set(orders_check["OrderID"])
valid_carts = set(carts_check["CartID"])

try:
    assert all(cid in valid_customers for cid in addresses_check["CustomerID"]), "❌ Invalid CustomerID in Addresses!"
    assert all(cid in valid_categories for cid in products_check["CategoryID"]), "❌ Invalid CategoryID!"
    assert all(sid in valid_suppliers for sid in products_check["SupplierID"]), "❌ Invalid SupplierID!"
    assert all(wid in valid_warehouses for wid in inventory_check["WarehouseID"]), "❌ Invalid WarehouseID!"
    assert all(pid in valid_products for pid in inventory_check["ProductID"]), "❌ Invalid ProductID in Inventory!"
    assert all(cid in valid_customers for cid in carts_check["CustomerID"]), "❌ Invalid CustomerID in Cart!"
    assert all(cid in valid_carts for cid in cart_items_check["CartID"]), "❌ Invalid CartID in CartItems!"
    assert all(pid in valid_products for pid in cart_items_check["ProductID"]), "❌ Invalid ProductID in CartItems!"
    assert all(cid in valid_customers for cid in orders_check["CustomerID"]), "❌ Invalid CustomerID in Orders!"
    assert all(oid in valid_orders for oid in order_items_check["OrderID"]), "❌ Invalid OrderID in OrderItems!"
    assert all(pid in valid_products for pid in order_items_check["ProductID"]), "❌ Invalid ProductID in OrderItems!"
    assert all(oid in valid_orders for oid in payments_check["OrderID"]), "❌ Invalid OrderID in Payments!"
    assert all(oid in valid_orders for oid in shipping_check["OrderID"]), "❌ Invalid OrderID in Shipping!"
    assert all(cid in valid_customers for cid in reviews_check["CustomerID"]), "❌ Invalid CustomerID in Reviews!"
    assert all(pid in valid_products for pid in reviews_check["ProductID"]), "❌ Invalid ProductID in Reviews!"
    assert all(oid in valid_orders for oid in returns_check["OrderID"]), "❌ Invalid OrderID in Returns!"
    assert all(pid in valid_products for pid in returns_check["ProductID"]), "❌ Invalid ProductID in Returns!"
    print("✓ All foreign key references are VALID")
except AssertionError as e:
    print(f"✗ {e}")

print("\n" + "="*50)
print("DATA GENERATION SUMMARY")
print("="*50)
print(f"Customers:        {len(customers_df):,}")
print(f"Addresses:        {len(addresses_df):,} (multiple per customer)")
print(f"Categories:       {len(categories_check):,}")
print(f"Suppliers:        {len(suppliers_df):,}")
print(f"Products:         {len(products_df):,}")
print(f"Warehouses:       {len(warehouses_df):,}")
print(f"Inventory:        {len(inventory_check):,}")
print(f"Carts:            {len(carts_check):,}")
print(f"CartItems:        {len(cart_items_check):,}")
print(f"Orders:           {len(orders_df):,}")
print(f"OrderItems:       {len(order_items_check):,}")
print(f"Payments:         {len(payments_check):,} (unique IDs)")
print(f"Shipping:         {len(shipping_check):,} (unique IDs)")
print(f"Reviews:          {len(reviews_check):,}")
print(f"Returns:          {len(returns_check):,}")
