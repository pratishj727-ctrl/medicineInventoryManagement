from display import display_inv
from readwrite import write_inv
from invoice import generate_receipts

#sell function for medicine
def sell(inv):
    customer_name = input('Enter Customer name: ')
    total = 0
    med_details = ''
    more = 'yes'
    while more == 'yes':
        display_inv(inv)

        try:
            unit = input('t=tablet / s=strip: ')
            choice = input('Medicine ID:  ')
            med_qty = int(input('Quantity: '))

            #prevents negative purchase
            if med_qty <= 0:
                print('Please enter a valid quantity!!!')
            # if id exists
            if choice in inv:
                med = inv[choice]
                if unit == 't':
                    if med_qty<= med[2]:
                        med_cost =  med_qty * med[3]
                        inv[choice][2] -= med_qty
                        disc = 0
                        total += med_cost
                        med_details += (f'{med[0]} x{med_qty} (tablet) = NPR. {med_cost} | discount:{disc}\n')
                    else:
                        print('Product low in stock')
                elif unit == 's':
                    required = med_qty * med[5]
                    if required <= med[2]:
                        med_cost = med_qty * med[4]

                        if med_qty >= 2:
                            disc = med_cost * 0.05
                            med_cost -= disc
                        else:
                            disc = 0
                        inv[choice][2] -= required
                        total += med_cost
                        med_details += f'{med[0]} x{med_qty} (strip) = NPR. {med_cost} | discount: {disc}\n'
                    else:
                        print('Product low in stock!!!')
                else:
                    print('Please enter a valid unit!')
            else:
                print('Please enter a valid medicine ID!')
        except ValueError:
            print('Please enter correct input!!!')

        more = input('Does customer want to add more medicines? (yes/no): ')
    generate_receipts(customer_name, med_details,total, 'sale')
    write_inv(inv)
# restock function
def medcine_restock(inv):
    suppliers_name = input('Enter Supplier name: ')
    total = 0
    med_details = ''
    more = 'yes'

    while more == 'yes':
        display_inv(inv)

        try:
            choice = input('Enter Medicine ID: ')
            med_unit = input('t=tablet / s=strip: ')
            med_qty = int(input('Quantity: '))
            #prevents neagtive restock
            if med_qty <= 0:
                print('Please enter a valid quantity!!!')
            #id validation
            if choice in inv:
                med = inv[choice]
                if med_unit == 't':
                    med_cost = med_qty * med[3]
                    inv[choice][2] += med_qty
                    total += med_cost
                    med_details += f'{med[0]} restocked x{med_qty} (tablet) = NPR. {med_cost}\n'
                elif med_unit == 's':
                    tablets = med_qty * med[5]
                    med_cost = med_qty * med[4]
                    inv[choice][2] += tablets
                    total += med_cost
                    med_details += f'{med[0]} restocked x{med_qty} (strip) = NPR. {med_cost}\n'
                else:
                    print('Invalid unit entered!!!')
        except ValueError:
            print('Invalid input entered!!!')
        more = input('Would you like to restock more items?')
    generate_receipts(suppliers_name, med_details,total, 'restock')
    write_inv(inv)
    
