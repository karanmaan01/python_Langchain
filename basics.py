#Part 1
print("WELCOME MAAN'S CAFE")

a=str(input("Enter your full name = "))
b=int(input("Enter your age = "))

#using strip and title
a= a.strip().title()

#use split
c=a.split() [0]

print("Hello",c+"! Welcome Maan's Cafe")

#Part 2

Menu ="Burger, Pizza , Pasta , Coffee"
print("Menu Items = ", Menu)

order_item = input("What Would you like to eat = ").strip().title()

# Check item
if order_item in Menu:
    Item = int(input("Enter number of item = "))
    price=150
    total_cost = price * Item 

    print("\nTotal Cost: Rs:",total_cost)

    #Part 3 Discount and Logic

    if b > 60:  # type: ignore
        discount = 20
    elif b < 18 or Item > 5:  # type: ignore
        discount = 10
    else:
        discount = 0

    discount_amount = total_cost * (discount / 100)            
    final_bill = total_cost - discount_amount

    print("Discount Applied:",discount,"%")
    print("Final Bill: Rs.",discount_amount)
    
    # Part 4 Nested Logic
    
    if final_bill > 500:
        if c.startswith("K") or c.startswith("S"):
            print("VIP CUSTOMER")

    # Nested For Loop    
     

    for i in range(2):
        for j in range(20):
            print("*", end="")
        print()

    print(" \n     RECEIPT")
    print("\nCustomer Name :", a)
    print("Item Ordered  :", order_item)
    print("Quantity      :" , Item)
    print("Final Bill    : Rs.",final_bill)

    for i in range(2):
        for j in range(20):
            print("*", end="")
        print()

else:
    print("Sorry!",order_item ,"is not available in our menu.")