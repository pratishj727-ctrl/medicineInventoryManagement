def display_inv(inv):
    print('\n=== Stocked Medicines ===\n')
    print(f'{'Medicine ID':<3} {'Name':<25} {'BrandName':<18} {'Stock':<8}{'Tablet':<12}{'Strip'}')
    print('='*85)

    for medicine_id, data in inv.items():
        medicine_name = data[0]
        medicine_brand = data[1]
        medicine_stock = data[2]
        price_tab = data[3]
        price_medstrip = data[4]

        print(f'{medicine_id:<12} '
              f'{medicine_name:<25} '
              f'{medicine_brand:<18} '
              f'{medicine_stock:<8} '
              f'{'NPR. '+ str(price_tab):<12} '
              f'{'NPR. '+ str(price_medstrip)}')
        
