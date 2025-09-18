from d_ef import create_base_contacts, create_business_contacts, spacename
from c_lass import BusinessContact, BaseContact

print('Hej pomoge ci stworzyc wizytowke! ')

while True:
    question_type_of_card = int(input('Jaki rodzaj wizytowki chcesz stworzyc? 1.Prywatna 2.Biznesowa 3.KONIEC '))
    if question_type_of_card == 1:
        how_many = int(input("Podaj ile wizytowek chcesz stoworzyc: "))
        create_base_contacts(how_many)
    if question_type_of_card == 2:
        how_many = int(input("Podaj ile wizytowek chcesz stoworzyc: "))
        create_business_contacts(how_many)
    if question_type_of_card == 3:
        break
    else:
        print('niesety ale mozesz wybrac tylko numer 1, 2 lub 3')
    
    for number, item in enumerate(spacename, start=1):
        print(f"{number}. {item}")

