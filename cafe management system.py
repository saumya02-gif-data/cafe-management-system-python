                                    # CAFE MANAGEMENT SYSTEM
# make a menu dictionary
menu = {'Pizza':80,
        'Pasta':60,
        'Burger':20,
        'Tea':20,
        'Salad':50,
        'Coffee':40}

# greeting customers
print('*-*-*-*-*-*-*-*-*-*-*-*-*-*-*','WELCOME TO HUNGRY CAFE','*-*-*-*-*-*-*-*-*-*-*-*-*-*-*')
name = input('Enter your name:\n')
print(f'Hello {name}')
print("\nHere's the menu")
print('Pizza:RS80\nPasta:RS60\nBurger:RS20\nTea:RS20\nSalad:RS50\nCoffee:RS40')

order_total = 0

item_1 = input('Enter the item you want to order:\n')
if item_1 in menu:
    order_total += menu[item_1]
    print(f'your item {item_1} has been added')
else:
    print(f'Sorry! This item {item_1} is not available\nPlease! order something from menu')

next_order= input('you want something else? (yes/no):\n')

if next_order == 'yes':
    item_2 = input('Enter your item:\n')
    if item_2 in menu:
        order_total +=  menu[item_2]
        print(f'your item {item_2} has been added')
        print('Your ordered has been confirmed')
    else:
        print(f'ordered item {item_2} is not available')
        order = input('you want something else? (yes/no)')
        if order== 'yes':
            item_3 = input('Enter your item:\n')
            order_total += menu[item_3]
            print('Your ordered has been confirmed')
        else:
            print('Your ordered has been confirmed')

else:
    print('Your ordered has been confirmed')

 # billing
bill_name = input('What name would you like to have on a bill?\n')

# GST details
gst_amount = (18/100)* order_total
total_amount = gst_amount + order_total

print(f'{bill_name}')
print(f'Total amount of items RS{order_total}')
print(f'Total bill is:RS{total_amount}\n Including 18% GST on your items')

print('*-*-*-*-*-*-* Thanks for visiting *-*-*-*-*-*-*')







