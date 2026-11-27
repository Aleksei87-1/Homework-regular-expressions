from pprint import pprint
import csv
import re
from collections import defaultdict

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# TODO 1: выполните пункты 1-3 ДЗ
contacts_dict = defaultdict(lambda: {
    'lastname': '', 'firstname': '', 'surname': '',
    'organization': '', 'position': '', 'phone': '', 'email': ''
})

header = contacts_list[0]
data_rows = contacts_list[1:]

for row in data_rows:
    raw_l, raw_f, raw_s, org, pos, phone, email = row
    
    full_name_str = " ".join([raw_l, raw_f, raw_s]).strip()
    name_parts = full_name_str.split()
    
    lastname = name_parts[0] if len(name_parts) > 0 else ""
    firstname = name_parts[1] if len(name_parts) > 1 else ""
    surname = name_parts[2] if len(name_parts) > 2 else ""
    
    phone_pattern = re.compile(
        r'(\+7|8)\s*\(?(\d{3})\)?\s*[-]?\s*(\d{3})\s*[-]?\s*(\d{2})\s*[-]?\s*(\d{2})'
        r'(?:\s*доб\.?\s*(\d+))?'
    )
    
    phone_match = phone_pattern.search(phone)
    if phone_match:
        formatted_phone = f"+7({phone_match.group(2)}){phone_match.group(3)}-{phone_match.group(4)}-{phone_match.group(5)}"
        if phone_match.group(6):
            formatted_phone += f" доб.{phone_match.group(6)}"
    else:
        formatted_phone = phone

    key = (lastname.lower(), firstname.lower())
    
    if not contacts_dict[key]['lastname']:
        contacts_dict[key]['lastname'] = lastname
        contacts_dict[key]['firstname'] = firstname
        contacts_dict[key]['surname'] = surname
    
    if not contacts_dict[key]['organization']: contacts_dict[key]['organization'] = org
    if not contacts_dict[key]['position']: contacts_dict[key]['position'] = pos
    if not contacts_dict[key]['phone']: contacts_dict[key]['phone'] = formatted_phone
    if not contacts_dict[key]['email']: contacts_dict[key]['email'] = email

contacts_list = [header]
for data in contacts_dict.values():
    contacts_list.append([
        data['lastname'], data['firstname'], data['surname'],
        data['organization'], data['position'], data['phone'], data['email']
    ])

pprint(contacts_list)

# TODO 2: сохраните получившиеся данные в другой файл
with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)
    