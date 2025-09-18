from faker import Faker
fake = Faker("pl_PL")

class Wizytowka:
    def __init__(self, imie, nazwisko, mail):
        self.imie = imie
        self.nazwisko = nazwisko
        self.mail = mail

    def __str__(self):
        return f'imie: {self.imie} nazwisko: {self.nazwisko} mail: {self.mail}'
    
    def contact(self):
        return f'kontaktuje sie z imie: {self.imie} nazwisko: {self.nazwisko} stanowisko: {fake.job()} mail: {self.mail}'
    
    @property
    def label_length(self):
        return len(self.imie) + len(self.nazwisko)

class BaseContact(Wizytowka):
    def __init__(self, imie, nazwisko, mail, telefon_prywatny):
        super().__init__(imie, nazwisko, mail)
        self.telefon_prywatny = telefon_prywatny

    @property
    def label_length(self):
        return len(self.imie) + len(self.nazwisko)

class BusinessContact(Wizytowka):
    def __init__(self, imie, nazwisko, mail, stanowisko, telefon_sluzbwy, nazwa_firmy):
        super().__init__(imie, nazwisko, mail)
        self.stanowisko = stanowisko
        self.telefon_sluzbowy = telefon_sluzbwy
        self.nazwa_firmy = nazwa_firmy

    def contact(self):
        return f"wybieram numer {self.telefon_sluzbowy} i kontatuje sie z {self.imie} {self.nazwisko}"
    
    @property #nie trzeba tego zapisywac bo dziedziczymy po klasie wizytowka. Ale bylo w poleceniu aby to zapisac wiec zapisiuje ;))
    def label_length(self):
        return len(self.imie) + len(self.nazwisko)

lista_wizytowek = []

def create_contacts(rodzaj_wizytowki, ilosc:int):
    if rodzaj_wizytowki == BaseContact:
        for i in range(ilosc):
            imie = fake.first_name()
            nazwisko = fake.last_name()
            mail = fake.email()
            tel = fake.phone_number()
            lista_wizytowek.append(BaseContact(imie, nazwisko, mail, tel))
    if rodzaj_wizytowki == BusinessContact:
        for i in range(ilosc):
            imie = fake.first_name()
            nazwisko = fake.last_name()
            mail = fake.email()
            stanowisko = fake.job()
            tel_sluzbowy = fake.phone_number()
            nazwa_firmy = fake.company()
            lista_wizytowek.append(BusinessContact(imie, nazwisko, mail, stanowisko, tel_sluzbowy, nazwa_firmy))

create_contacts(BaseContact, 3)

print([i for i in lista_wizytowek])


