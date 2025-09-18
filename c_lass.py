from faker import Faker
fake = Faker("pl_PL")

class Card:
    def __init__(self, name, surename, mail):
        self.name = name
        self.surename = surename
        self.mail = mail

    def __str__(self):
        return f'name: {self.name} surename: {self.surename} mail: {self.mail}'
    
    def contact(self):
        return f'kontaktuje sie z name: {self.name} surename: {self.surename} stanowisko: {fake.job()} mail: {self.mail}'
    
    @property
    def label_length(self):
        return len(self.name) + len(self.surename)

class BaseContact(Card):
    def __init__(self, name, surename, mail, phone_pv):
        super().__init__(name, surename, mail)
        self.phone_pv = phone_pv

    @property
    def label_length(self):
        return len(self.name) + len(self.surename)

class BusinessContact(Card):
    def __init__(self, name, surename, mail, stanowisko, phone_publi, nazwa_firmy):
        super().__init__(name, surename, mail)
        self.stanowisko = stanowisko
        self.phoneefon_sluzbowy = phone_publi
        self.nazwa_firmy = nazwa_firmy

    def contact(self):
        return f"wybieram numer {self.phoneefon_sluzbowy} i kontatuje sie z {self.name} {self.surename}"
    
    @property #nie trzeba tego zapisywac bo dziedziczymy po klasie wizytowka. Ale bylo w poleceniu aby to zapisac wiec zapisiuje ;))
    def label_length(self):
        return len(self.name) + len(self.surename)
