import re


#  EMAIL VALIDATION 
def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    if re.match(pattern, email):
        return True

    return False


#  PHONE VALIDATION
def validate_phone(phone):

    if phone.isdigit() and len(phone) == 10:
        return True

    return False


#  AGE VALIDATION 
def validate_age(age):

    if age.isdigit():

        age = int(age)

        if 1 <= age <= 100:
            return True

    return False