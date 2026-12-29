list_of_available_products = '''
----------------SMART MART----------------
1. RICE   - ₹60/kg
2. SUGAR  - ₹45/kg
3. MILK   - ₹30/litre
4. BREAD  - ₹40/packet
5. EGGS   - ₹70/dozen
------------------------------------------
'''

print("list_of_available_products:", list_of_available_products)
total_amount = 0
CART = []
customer_name = input("enter customer name: ")
customer_age = int(input("enter customer age: "))

while True:
    product = input("enter product name: ").strip().upper()
    quantity = int(input("enter quantity: "))
    product_price = 0
    if product == "RICE":
        product_price = 60 * quantity
    elif product == "SUGAR":
        product_price = 45 * quantity
    elif product == "MILK":
        product_price = 30 * quantity
    elif product == "BREAD":
        product_price = 40 * quantity
    elif product == "EGGS":
        product_price = 70 * quantity

    print("product_price:", product_price)
    total_amount += product_price
    CART.append((product, quantity, product_price))
    choice = input("do you want to continue shopping? (yes/no): ").strip().lower()
    if choice == "no":
        break
    total_amount = 1500
discount_percentage = 10


discount = (total_amount * discount_percentage) / 100


final_amount = total_amount - discount


print("Total Amount:", total_amount)
print("Discount:", discount)
print("Final Amount:", final_amount)

print("\n========== SMART MART ==========\n")
print(f"Customer Name : {customer_name}\n")
print(f"{'Product':<15}{'Quantity':<12}{'Price'}")
print("-" * 36)

for item_name, item_qty, item_price in CART:
    print(f"{item_name:<15}{item_qty:<12}₹{item_price}")

print("\n" + "-" * 36)
print(f"{'Total Amount':<27}₹{total_amount}")
print(f"{'Discount':<27}₹{discount}")
print("-" * 36)
print(f"{'Final Amount':<27}₹{final_amount}\n")
print("Thank you for shopping!")
print("=" * 36) 