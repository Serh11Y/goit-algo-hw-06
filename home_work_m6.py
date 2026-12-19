from collections import UserDict


class Field: # було надано шаблоном ДЗ
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field): # не було ніяких умов в завданні тому тут нічого не робив
    pass

class Phone(Field):
    def __init__(self, value):
        if not (isinstance(value, str) and value.isdigit() and len(value) == 10):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value) # була умова про наслідування із Field
    
class Record: 
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        to_remove_phone = self.find_phone(phone)
        if to_remove_phone is None:
            raise ValueError(f"Phone {phone} not found.")
        self.phones.remove(to_remove_phone)

    def edit_phone(self, old_phone, new_phone):
        to_edit_phone = self.find_phone(old_phone)
        if to_edit_phone is None:
            raise ValueError(f"Phone {old_phone} not found.")
        checked = Phone(new_phone)
        index = self.phones.index(to_edit_phone)
        self.phones[index] = checked

    def find_phone(self, phone):
        for item in self.phones:
            if item.value == phone:
                return item
        return None

    def __str__(self): # цей метод був у шаблоні, всі інші із технічного завдання
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict): # робив речення за реченням із технічного завдання
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        self.data.pop(name, None)

    def __str__(self):
        return "\n".join(str(record) for record in self.data.values())

# блок рекомендованих перевірок із ДЗ, як вони були надані в ДЗ
book = AddressBook()

john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")
book.add_record(john_record)

john = book.find("John")
# john.edit_phone("1234567890", "1112223333")
found_phone = john.find_phone("5555555555")
# print(f"{john.name}: {found_phone}") 
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)
# print(john)
print(book)
# book.delete("Jane")







