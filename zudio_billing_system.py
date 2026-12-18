
import os
import json
from datetime import datetime

# ==========================================
# ZUDIO RETAIL SALES & CUSTOMER BILLING SYSTEM
# ==========================================

STORE_NAME = "ZUDIO FASHION STORE"
GST_RATE = 5
DATA_FILE = "zudio_data.json"
BILL_FOLDER = "ZUDIO_BILLS"

# ==========================================
# PRODUCT DATABASE
# ==========================================

products = {
    101: {"name": "Men T-Shirt", "category": "Men", "price": 399, "stock": 50},
    102: {"name": "Men Shirt", "category": "Men", "price": 699, "stock": 40},
    103: {"name": "Men Jeans", "category": "Men", "price": 999, "stock": 30},
    104: {"name": "Men Hoodie", "category": "Men", "price": 899, "stock": 25},

    201: {"name": "Women Top", "category": "Women", "price": 499, "stock": 50},
    202: {"name": "Women Kurti", "category": "Women", "price": 799, "stock": 35},
    203: {"name": "Women Jeans", "category": "Women", "price": 999, "stock": 30},
    204: {"name": "Women Dress", "category": "Women", "price": 1199, "stock": 20},

    301: {"name": "Kids T-Shirt", "category": "Kids", "price": 249, "stock": 40},
    302: {"name": "Kids Shorts", "category": "Kids", "price": 299, "stock": 35},
    303: {"name": "Kids Dress", "category": "Kids", "price": 599, "stock": 25},

    401: {"name": "Sports Shoes", "category": "Footwear", "price": 1299, "stock": 20},
    402: {"name": "Slippers", "category": "Footwear", "price": 199, "stock": 60},
    403: {"name": "Casual Shoes", "category": "Footwear", "price": 999, "stock": 25},

    501: {"name": "Hand Bag", "category": "Accessories", "price": 599, "stock": 30},
    502: {"name": "Cap", "category": "Accessories", "price": 199, "stock": 40}
}

sales_history = []


# ==========================================
# DATA STORAGE
# ==========================================

def load_data():
    global products, sales_history

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)

            products = {
                int(key): value
                for key, value in data["products"].items()
            }

            sales_history = data.get("sales", [])

        except (json.JSONDecodeError, KeyError, ValueError):
            print("Data file error. Starting with default data.")


def save_data():
    data = {
        "products": products,
        "sales": sales_history
    }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# ==========================================
# DISPLAY FUNCTIONS
# ==========================================

def line():
    print("=" * 65)


def header():
    line()
    print("             ZUDIO RETAIL MANAGEMENT SYSTEM")
    print("                 CUSTOMER BILLING")
    line()


def display_products():
    line()
    print("                 AVAILABLE PRODUCTS")
    line()

    print(f"{'ID':<8}{'PRODUCT':<20}{'CATEGORY':<15}{'PRICE':<10}{'STOCK'}")
    print("-" * 65)

    for pid, p in products.items():
        print(
            f"{pid:<8}{p['name']:<20}"
            f"{p['category']:<15}"
            f"Rs.{p['price']:<7}{p['stock']}"
        )

    line()


# ==========================================
# CUSTOMER DETAILS
# ==========================================

def customer_details():
    print("\nCUSTOMER DETAILS")

    name = input("Customer Name: ").strip()
    phone = input("Mobile Number: ").strip()

    if not name:
        print("Customer name is required!")
        return None

    if not phone.isdigit() or len(phone) != 10:
        print("Enter a valid 10-digit mobile number!")
        return None

    return {
        "name": name,
        "phone": phone
    }


# ==========================================
# PRODUCT SEARCH
# ==========================================

def search_product():
    keyword = input("Enter product name: ").strip().lower()

    found = False

    for pid, p in products.items():
        if keyword in p["name"].lower():
            print(
                pid, "|", p["name"],
                "| Rs.", p["price"],
                "| Stock:", p["stock"]
            )
            found = True

    if not found:
        print("Product not found!")


# ==========================================
# ADD TO CART
# ==========================================

def create_cart():
    cart = {}

    while True:
        display_products()

        print("\nEnter 0 to finish shopping.")

        try:
            pid = int(input("Enter Product ID: "))

            if pid == 0:
                break

            if pid not in products:
                print("Invalid Product ID!")
                continue

            quantity = int(input("Enter Quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero!")
                continue

            already_added = cart.get(pid, 0)
            available = products[pid]["stock"] - already_added

            if quantity > available:
                print("Insufficient stock!")
                continue

            cart[pid] = already_added + quantity

            print("Product added successfully!")

        except ValueError:
            print("Please enter valid numbers!")

    return cart


# ==========================================
# BILL GENERATION
# ==========================================

def generate_bill(customer, cart):

    if not cart:
        print("Cart is empty!")
        return

    subtotal = 0
    bill_items = []

    for pid, quantity in cart.items():

        product = products[pid]

        amount = product["price"] * quantity
        subtotal += amount

        bill_items.append({
            "id": pid,
            "name": product["name"],
            "quantity": quantity,
            "price": product["price"],
            "amount": amount
        })

    print("\nDISCOUNT")

    try:
        discount_percent = float(
            input("Enter Discount Percentage (0-100): ")
        )

        if not 0 <= discount_percent <= 100:
            print("Invalid discount. Setting discount to 0%.")
            discount_percent = 0

    except ValueError:
        discount_percent = 0

    discount = subtotal * discount_percent / 100

    taxable_amount = subtotal - discount

    gst = taxable_amount * GST_RATE / 100

    grand_total = taxable_amount + gst

    bill_number = datetime.now().strftime("ZUD%Y%m%d%H%M%S%f")

    bill_date = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    bill = f"""
============================================================
                   {STORE_NAME}
                  RETAIL SALES BILL
============================================================

Bill Number : {bill_number}
Date        : {bill_date}

Customer    : {customer['name']}
Mobile      : {customer['phone']}

------------------------------------------------------------
{'PRODUCT':<20}{'QTY':<8}{'PRICE':<12}{'AMOUNT':<12}
------------------------------------------------------------
"""

    for item in bill_items:
        bill += (
            f"{item['name']:<20}"
            f"{item['quantity']:<8}"
            f"{item['price']:<12}"
            f"{item['amount']:<12.2f}\n"
        )

    bill += f"""
------------------------------------------------------------
Subtotal              : Rs. {subtotal:.2f}
Discount ({discount_percent}%)       : Rs. {discount:.2f}
Taxable Amount         : Rs. {taxable_amount:.2f}
GST ({GST_RATE}%)             : Rs. {gst:.2f}
------------------------------------------------------------
GRAND TOTAL            : Rs. {grand_total:.2f}
============================================================

             THANK YOU FOR SHOPPING!
                 VISIT AGAIN!
============================================================
"""

    print(bill)

    # Save bill file
    os.makedirs(BILL_FOLDER, exist_ok=True)

    bill_path = os.path.join(
        BILL_FOLDER, bill_number + ".txt"
    )

    with open(bill_path, "w") as file:
        file.write(bill)

    # Update stock
    for pid, quantity in cart.items():
        products[pid]["stock"] -= quantity

    # Save sales history
    sales_history.append({
        "bill_number": bill_number,
        "date": bill_date,
        "customer": customer["name"],
        "phone": customer["phone"],
        "subtotal": subtotal,
        "discount": discount,
        "gst": gst,
        "total": grand_total,
        "items": bill_items
    })

    save_data()

    print("Bill saved successfully!")
    print("Bill Location:", bill_path)


# ==========================================
# SALES HISTORY
# ==========================================

def sales_history_report():

    line()
    print("                  SALES HISTORY")
    line()

    if not sales_history:
        print("No sales records available!")
        return

    for sale in sales_history:

        print("Bill Number :", sale["bill_number"])
        print("Date        :", sale["date"])
        print("Customer    :", sale["customer"])
        print("Total       : Rs.", round(sale["total"], 2))
        print("-" * 65)


# ==========================================
# SALES SUMMARY
# ==========================================

def sales_summary():

    total_bills = len(sales_history)

    total_sales = sum(
        sale["total"] for sale in sales_history
    )

    total_gst = sum(
        sale["gst"] for sale in sales_history
    )

    total_discount = sum(
        sale["discount"] for sale in sales_history
    )

    total_items = sum(
        item["quantity"]
        for sale in sales_history
        for item in sale["items"]
    )

    line()
    print("                  SALES SUMMARY")
    line()

    print("Total Bills     :", total_bills)
    print("Total Sales     : Rs.", round(total_sales, 2))
    print("Total GST       : Rs.", round(total_gst, 2))
    print("Total Discount  : Rs.", round(total_discount, 2))
    print("Items Sold      :", total_items)

    line()


# ==========================================
# DAILY SALES REPORT
# ==========================================

def daily_sales_report():

    today = datetime.now().strftime("%d-%m-%Y")

    today_sales = [
        sale for sale in sales_history
        if sale["date"].startswith(today)
    ]

    total = sum(
        sale["total"] for sale in today_sales
    )

    line()
    print("                 DAILY SALES REPORT")
    line()

    print("Date          :", today)
    print("Total Bills   :", len(today_sales))
    print("Total Sales   : Rs.", round(total, 2))

    line()


# ==========================================
# TOP SELLING PRODUCTS
# ==========================================

def top_selling_products():

    sold_products = {}

    for sale in sales_history:

        for item in sale["items"]:

            name = item["name"]

            sold_products[name] = (
                sold_products.get(name, 0)
                + item["quantity"]
            )

    line()
    print("                TOP SELLING PRODUCTS")
    line()

    if not sold_products:
        print("No sales available!")
        return

    ranking = sorted(
        sold_products.items(),
        key=lambda x: x[1],
        reverse=True
    )

    for rank, (name, quantity) in enumerate(ranking[:10], 1):
        print(rank, ".", name, "| Sold:", quantity)


# ==========================================
# STOCK MANAGEMENT
# ==========================================

def stock_report():

    line()
    print("                  STOCK REPORT")
    line()

    for pid, p in products.items():

        status = "LOW STOCK" if p["stock"] <= 5 else "AVAILABLE"

        print(
            pid, "|", p["name"],
            "| Stock:", p["stock"],
            "|", status
        )


def add_stock():

    display_products()

    try:
        pid = int(input("Enter Product ID: "))

        if pid not in products:
            print("Invalid Product ID!")
            return

        quantity = int(input("Enter Stock Quantity to Add: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            return

        products[pid]["stock"] += quantity

        save_data()

        print("Stock updated successfully!")

    except ValueError:
        print("Invalid input!")


# ==========================================
# PREVIOUS BILL SEARCH
# ==========================================

def search_bill():

    keyword = input("Enter Bill Number: ").strip()

    for sale in sales_history:

        if sale["bill_number"] == keyword:

            line()
            print("BILL DETAILS")
            line()

            print("Bill Number :", sale["bill_number"])
            print("Customer    :", sale["customer"])
            print("Mobile      :", sale["phone"])
            print("Date        :", sale["date"])

            for item in sale["items"]:
                print(
                    item["name"],
                    "| Qty:", item["quantity"],
                    "| Amount:", item["amount"]
                )

            print("Total : Rs.", round(sale["total"], 2))
            return

    print("Bill not found!")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    load_data()

    while True:

        header()

        print("1. Customer Billing")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Sales History")
        print("5. Sales Summary")
        print("6. Daily Sales Report")
        print("7. Top Selling Products")
        print("8. Stock Report")
        print("9. Add Stock")
        print("10. Search Previous Bill")
        print("0. Exit")

        line()

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":

            customer = customer_details()

            if customer:

                cart = create_cart()

                if cart:
                    generate_bill(customer, cart)
                else:
                    print("Shopping cancelled.")

        elif choice == "2":
            display_products()

        elif choice == "3":
            search_product()

        elif choice == "4":
            sales_history_report()

        elif choice == "5":
            sales_summary()

        elif choice == "6":
            daily_sales_report()

        elif choice == "7":
            top_selling_products()

        elif choice == "8":
            stock_report()

        elif choice == "9":
            add_stock()

        elif choice == "10":
            search_bill()

        elif choice == "0":

            save_data()

            print("\nThank you for using ZUDIO SYSTEM!")
            print("Program Closed Successfully.")
            break

        else:
            print("Invalid choice! Try again.")


# ==========================================
# PROGRAM START
# ==========================================

if __name__ == "__main__":
    main()
