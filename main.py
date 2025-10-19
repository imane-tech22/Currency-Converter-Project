import os
import time

dictionary={'USD':1.0,
            'EUR':0.85,
            'EGP':30.9,
            'RMB':6.5
}
def clear():
    os.system('cls' if os.name=='nt' else 'clear')
def prices ():
    print("Welcome to 'Currency converter'")
    note=r'''||====================================================================||
||//$\\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\//$\\||
||(100)==================| FEDERAL RESERVE NOTE |================(100)||
||\\$//        ~         '------========--------'                \\$//||
||<< /        /$\              // ____ \\                         \ >>||
||>>|  12    //L\\            // ///..) \\         L38036133B   12 |<<||
||<<|        \\ //           || <||  >\  ||                        |>>||
||>>|         \$/            ||  $$ --/  ||        One Hundred     |<<||
||<<|      L38036133B        *\\  |\_/  //* series                 |>>||
||>>|  12                     *\\/___\_//*   1989                  |<<||
||<<\      Treasurer     ______/Franklin\________     Secretary 12 />>||
||//$\                 ~|UNITED STATES OF AMERICA|~               /$\\||
||(100)===================  ONE HUNDRED DOLLARS =================(100)||
||\\$//\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\\$//||
||====================================================================||'''
    print(note)
    print('''
    
------------------------------------------------------------------------''')
    for key,value in dictionary.items():
        print(f'{key}:{value}')
prices()

def transforming():
    convert_from=input('Choose a currency to convert from').upper()
    while True:
       amount=input('Enter the amount:')
       if amount.isdigit():
           amount=float(amount)
           sure=input(f'You entered {amount} are you sure? Y/N ').lower()
           if sure=='y':
               break
       else:
           print('Please write the right amount!')
    clear()
    convert_to=input('Choose a currency to convert to ').upper()
    print('Analyzing your request.... Please wait')
    time.sleep(2)
    print(f"Checking for {convert_to}'s best rates available.... Please wait")
    time.sleep(2)
    print(f'Getting a discount price for {convert_from}....Please wait')
    time.sleep(2)

    if convert_from not in dictionary or convert_to not in dictionary:
           print('Invalid currency conversion canceled')
           time.sleep(3)
           clear()
           prices()
           transforming()
    else:
           clear()
           converting=dictionary[convert_to]/dictionary[convert_from]
           converted_amount=amount*converting
           print(f'Preparing the deal for {convert_from} to {convert_to}....Please wait ')
           time.sleep(2)
           print(f'Exchange Rate:1{convert_from}= {converting} {convert_to} ')
           print(f'{amount} {convert_from} is equal to {round(converted_amount,2)} {convert_to} ')
    yesno=input('Do you accept this transaction? Y/N').lower()
    if yesno=='n':
        print('Transaction canceled')
        perform=input('Do you want to perform another conversion?Y/N').lower()
        if perform=='y':
            prices()
            transforming()
        else:
            print('Okay as you want')
    else:
        print('I am happy that you are satisfied')
transforming()

