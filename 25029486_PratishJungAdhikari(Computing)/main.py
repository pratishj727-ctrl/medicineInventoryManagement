from operation import sell
from operation import medcine_restock
from readwrite import read_inv

def main():
    inv = read_inv()

    while True:
        print('\n1. Sell Medicine')
        print('2. Restock Medicine')
        print('3. Exit Program')

        choice = input('Please enter Task for the day: ')
        if choice != '1' and choice != '2' and choice != '3':
            print('Enter a valid Task!!!')
        elif choice == '1':
            sell(inv)
        elif choice == '2':
            medcine_restock(inv)
        elif choice == '3':
            print('Exiting program.....')
            break
main()
