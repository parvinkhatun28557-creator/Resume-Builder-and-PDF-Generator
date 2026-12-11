
def validate_name(name):
    if name == "":
        return False
    else:
        return True


def validate_email(email):
    if "@" in email and "." in email:
        return True
    else:
        return False


def validate_phone(phone):
    if phone.isdigit() and len(phone) == 10:
        return True
    else:
        return False