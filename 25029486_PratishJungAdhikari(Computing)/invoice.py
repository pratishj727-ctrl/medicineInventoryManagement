import datetime

def generate_receipts(name, details, total, t):

    time_present = datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S')

    file = f'invoices/{t}_{name}_{time_present}.txt'

    with open(file, 'w') as ft:
        ft.write('====== Invoice ======\n')
        ft.write('Name: ' + name + '\n')
        ft.write('Date: ' + datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S') + '\n\n')
        ft.write(details)
        ft.write('\nTotal: NPR.' + str(total))
        
