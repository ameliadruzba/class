from c_lass import BaseContact, BusinessContact, fake

spacename = []


def create_base_contacts(count:int):
    for i in range(count):
        name = fake.first_name()
        surename = fake.last_name()
        mail = fake.email()
        phone = fake.phone_number()
        spacename.append(BaseContact(name, surename, mail, phone))

def create_business_contacts(count:int):
    for i in range(count):
        name = fake.first_name()
        surename = fake.last_name()
        mail = fake.email()
        stanowisko = fake.job()
        phone_sluzbowy = fake.phone_number()
        nazwa_firmy = fake.company()
        spacename.append(BusinessContact(name, surename, mail, stanowisko, phone_sluzbowy, nazwa_firmy))
