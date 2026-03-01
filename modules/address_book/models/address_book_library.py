from collections import UserDict


class PhoneException(Exception):
    pass


class RecordException(Exception):
    pass


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    # реалізація класу
		pass


class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise PhoneException(f"Phone number {value} must be a 10-digit string")
        super().__init__(value)


class Record:
    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

    def add_phone(self, phone: str):
        if not any(p.value == phone for p in self.phones):
            self.phones.append(Phone(phone))

    def edit_phone(self, old_phone: str, new_phone: str):
        for index, p in enumerate(self.phones):
            if p.value == old_phone:
                self.phones[index] = Phone(new_phone)
                return
        raise PhoneException(f"Phone number {old_phone} not found")

    def find_phone(self, phone: str):
        for p in self.phones:
            if p.value == phone:
                return p.value
        return None
    

class AddressBook(UserDict):
    def add_record(self, record: Record):
        if not self.find(record.name.value):
            self.data[record.name.value] = record        
    
    def find(self, search: str):
        return self.data.get(search)
    
    def delete(self, name):
        if name in self.data:
            del self.data[name]