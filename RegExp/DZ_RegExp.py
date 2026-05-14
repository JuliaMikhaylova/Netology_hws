from pprint import pprint
import re

# читаем адресную книгу в формате CSV в список contacts_list
import csv
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
# pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ

def corr_full_name(contact):
    """ Приведение ФИО к единообразию"""
    full_name = " ".join(contact[:3]).split()
    lastname = full_name[0] if len(full_name) > 0 else ""
    firstname = full_name[1] if len(full_name) > 1 else ""
    surname = full_name[2] if len(full_name) > 2 else ""

    return [lastname, firstname, surname] + contact[3:]

def corr_phone(contact):
    """ Приведение телефона к единому формату"""
    phone_pattern = r"(\+7|8)?[\s*]?[\(]?(\d{3})[\)]?[-\s]?(\d{3})[-]?(\d{2})[-]?(\d{2})[\s*]?[\(]?(доб\.)?[\s]?(\d{4})?[\)]?"
    phone_pattern_ext = r"[\s*]?[\(]?(доб\.)[\s]?(\d{4})[\)]?"

    # Шаблон для замены без доб. номера +7(цифры)цифры-цифры-цифры
    replace_pattern = r"+7(\2)\3-\4-\5"
    # Шаблон для замены с доб. номером +7(цифры)цифры-цифры-цифры доб.цифры
    replace_pattern_ext = r"+7(\2)\3-\4-\5 \6\7"

    if re.search(phone_pattern, contact[5]):
        if re.search(phone_pattern_ext, contact[5]):
            return re.sub(phone_pattern, replace_pattern_ext, contact[5])
        else:
            return re.sub(phone_pattern, replace_pattern, contact[5])


# Приводим все контакты к единому виду
corrected_contacts = []

for contact in contacts_list:
    if contact[0] == "lastname":
        corrected_contacts.append(contact)
        continue

    corrected_contact = corr_full_name(contact)

    corrected_contact[5] = corr_phone(contact)

    corrected_contacts.append(corrected_contact)

# Объединяем дубликаты
unique_contacts = {}

for contact in corrected_contacts:
    if contact[0] == "lastname":
        continue

    key = (contact[0], contact[1])

    if key not in unique_contacts:
        unique_contacts[key] = contact
    else:
        exist_contact = unique_contacts[key]
        for i in range(len(contact)):
            if not exist_contact[i] and contact[i]:
                exist_contact[i] = contact[i]

# Формируем итоговые данные
final_contacts = [corrected_contacts[0]]
for contact in unique_contacts.values():
    final_contacts.append(contact)


# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(final_contacts)

print("Результат:")
pprint(final_contacts)
