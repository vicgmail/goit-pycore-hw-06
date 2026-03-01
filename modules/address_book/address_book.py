from models.address_book_library import AddressBook, Record


def create_address_book():
    try:
        # Створення нової адресної книги
        book = AddressBook()

        # Створення запису для John
        john_record = Record("John")
        john_record.add_phone("1234567890")
        john_record.add_phone("5555555555")
        john_record.add_phone("5555555555")

        # Додавання запису John до адресної книги
        book.add_record(john_record)

        # Створення та додавання нового запису для Jane
        jane_record = Record("Jane")
        jane_record.add_phone("9876543210")
        jane_record.add_phone("9876543211")
        jane_record.add_phone("9876543212")
        jane_record.add_phone("9876543212")
        book.add_record(jane_record)

        # Виведення всіх записів у книзі
        for name, record in book.data.items():
            print(name, record)

        # Знаходження та редагування телефону для John
        john = book.find("John")
        john.edit_phone("1234567890", "1112223333")
        john.edit_phone("1112223333", "1112223334")

        print(john)  # Виведення: Contact name: John

        # Пошук конкретного телефону в записі John
        found_phone = john.find_phone("5555555555")
        if (found_phone):
            print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

        # Видалення запису Jane
        book.delete("Jane")

        # Пошук неіснуючого телефону в записі John
        search_number = "5555555556"
        found_phone = john.find_phone(search_number)
        if (not found_phone):
            print(f"{john.name}: {search_number} not found")  # Виведення: 5555555555
            
        john.edit_phone("1112223334", "1112223333456")

    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    create_address_book()
    

if __name__ == "__main__":
    main()