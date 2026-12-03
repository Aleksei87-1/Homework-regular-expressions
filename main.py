from pprint import pprint
import csv
import re
from collections import defaultdict

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

contacts_dict = defaultdict(lambda: {
    'lastname': '', 'firstname': '', 'surname': '',
    'organization': '', 'position': '', 'phone': '', 'email': ''
})

header = contacts_list[0]
data_rows = contacts_list[1:]

phone_pattern = re.compile(
    r'(\+7|8)\s*\(?(\d{3})\)?\s*[-]?\s*(\d{3})\s*[-]?\s*(\d{2})\s*[-]?\s*(\d{2})'
    r'(?:\s*\(?доб\.?\s*(\d+)\)?)?'
)
email_pattern = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')

for row in data_rows:
    if not row:
        continue

    def get_val(idx):
        return row[idx].strip() if idx < len(row) else ""

    raw_l = get_val(0)
    raw_f = get_val(1)
    raw_s = get_val(2)
    org = get_val(3)
    pos = get_val(4)
    phone_col = get_val(5)
    email_col = get_val(6)

    full_name_str = " ".join([raw_l, raw_f, raw_s]).strip()
    name_parts = full_name_str.split()
    
    lastname = name_parts[0] if len(name_parts) > 0 else ""
    firstname = name_parts[1] if len(name_parts) > 1 else ""
    surname = name_parts[2] if len(name_parts) > 2 else ""

    phone_match = phone_pattern.search(phone_col)
    if phone_match:
        formatted_phone = f"+7({phone_match.group(2)}){phone_match.group(3)}-{phone_match.group(4)}-{phone_match.group(5)}"
        if phone_match.group(6):
            formatted_phone += f" доб.{phone_match.group(6)}"
    else:
        formatted_phone = phone_col 

    email_match = email_pattern.search(phone_col)
    final_email = email_col
    if email_match:
        final_email = email_match.group(0)
        formatted_phone = formatted_phone.replace(final_email, "").strip()

    key = (lastname.lower(), firstname.lower())
    
    if not contacts_dict[key]['lastname']:
        contacts_dict[key]['lastname'] = lastname
        contacts_dict[key]['firstname'] = firstname
        contacts_dict[key]['surname'] = surname
    
    if not contacts_dict[key]['organization']: contacts_dict[key]['organization'] = org
    if not contacts_dict[key]['position']: contacts_dict[key]['position'] = pos
    if not contacts_dict[key]['phone']: contacts_dict[key]['phone'] = formatted_phone
    if not contacts_dict[key]['email']: contacts_dict[key]['email'] = final_email

contacts_list = [header]
for data in contacts_dict.values():
    contacts_list.append([
        data['lastname'], data['firstname'], data['surname'],
        data['organization'], data['position'], data['phone'], data['email']
    ])

pprint(contacts_list)

with open("phonebook.csv", "w", encoding="utf-8", newline='') as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(contacts_list)