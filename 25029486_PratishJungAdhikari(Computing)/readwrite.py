def read_inv():
    inventory = {}
    try:

        with open('medicineInventory.txt', 'r') as file:
            medicine_id = 1

            for line in file:
                data = line.strip().split(',')
                inventory[medicine_id] = [
                    data[0],
                    data[1],
                    int(data[2]),
                    int(data[3]),
                    int(data[4]),
                    int(data[5])
                    ]
                medicine_id += 1

    except FileNotFoundError:
        print('medicineInventory file not found!!!')

    return inventory

def write_inv(inv):
    # file with updated stocks are overwritten
    with open('medicineInventory.txt', 'w') as ft:
        for key, med in inv.items():
            line = f'{med[0]},{med[1]},{med[2]},{med[3]},{med[4]},{med[5]}\n'

            ft.write(line)
            
