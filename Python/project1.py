
menu={
    'Pizza':40,
    'Pasta':50,
    'Burger':60,
    'Salad':70,
    'Coffee':80
}
print("Welcome to our PYTHON Resturant")
print("Pizza:Rs/-40\nPasta:Rs/-50\nBurger:Rs/-60\nSalad:Rs/-70\nCoffee:Rs/-80")


total_order=0
item1=input("Enter what you want to order=")
if item1 in menu:
    total_order +=menu[item1]
    print(f"your item {item1} has been added to your order")
else:
    print(f"Ordered item {item1} not avaliable in our menu")


another_order=input("Do you want to order another item?(Yes/No)")
if another_order =='Yes':
    item2=input("Enter the name of second order=")
    if item2 in menu:
        total_order+=menu[item2]
        print(f"Item {item2} has been added to order")
    else:
        print(f"Odered item {item2} is not avaliable!")

print(f"The total amount of items is {total_order}")