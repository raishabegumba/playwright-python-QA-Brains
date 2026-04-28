import random
import string


# -----------------------------
# AUTH TEST DATA
# -----------------------------

VALID_USER = {
    "email": "student@qabrains.com",
    "password": "Password123"
}

INVALID_USERS = [
    {
        "email": "wrong@qabrains.com",
        "password": "Password123",
        "reason": "invalid_email"
    },
    {
        "email": "student@qabrains.com",
        "password": "WrongPassword",
        "reason": "invalid_password"
    },
    {
        "email": "",
        "password": "",
        "reason": "blank_credentials"
    },
    {
        "email": "badformat",
        "password": "Password123",
        "reason": "invalid_email_format"
    }
]


# -----------------------------
# CHECKOUT TEST DATA
# -----------------------------

VALID_CHECKOUT = {
    "first_name": "Raisha",
    "last_name": "Begum",
    "zip_code": "400052"
}

BOUNDARY_CHECKOUT = {
    "first_name_max": "A" * 50,
    "last_name_max": "B" * 50,
    "zip_min": "1",
    "zip_max": "999999"
}

INVALID_CHECKOUT = [
    {
        "first_name": "",
        "last_name": "Begum",
        "zip_code": "400052",
        "reason": "missing_first_name"
    },
    {
        "first_name": "Raisha",
        "last_name": "",
        "zip_code": "400052",
        "reason": "missing_last_name"
    },
    {
        "first_name": "Raisha",
        "last_name": "Begum",
        "zip_code": "",
        "reason": "missing_zip"
    },
    {
        "first_name": "123",
        "last_name": "456",
        "zip_code": "@@@",
        "reason": "invalid_characters"
    }
]


# -----------------------------
# PRODUCTS
# -----------------------------

PRODUCTS = {
    "shirt": "Sample Shirt Name",
    "shoe": "Sample Shoe Name",
    "jacket": "Sample Jacket Name",
    "tshirt": "Sample T-Shirt Name",
    "sunglass": "Sample Sunglass Name"
}


# -----------------------------
# SORT OPTIONS
# -----------------------------

SORT_OPTIONS = [
    "A to Z (Ascending)",
    "Z to A (Descending)",
    "Low to High (Price)",
    "High to Low (Price)"
]


# -----------------------------
# GENERATORS
# -----------------------------

def random_email():
    token = ''.join(random.choices(string.ascii_lowercase, k=6))
    return f"{token}@mailinator.com"


def random_name(length=8):
    return ''.join(random.choices(string.ascii_letters, k=length))


def random_zip(length=6):
    return ''.join(random.choices(string.digits, k=length))


def random_checkout_user():
    return {
        "first_name": random_name(),
        "last_name": random_name(),
        "zip_code": random_zip()
    }