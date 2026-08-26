# Iranian Bank Card Number Validator 🇮🇷💳

A simple Python utility for validating Iranian bank card numbers using the Luhn algorithm.

## 📌 About the Project

This project provides a simple CardNumberValidator class for validating Iranian bank card numbers.

The validator checks whether a card number:

- Contains only numeric characters
- Has exactly 16 digits
- Passes the Luhn checksum validation

## ⚙️ How It Works

The validator processes the card number from right to left and applies the Luhn algorithm.

Digits in specific positions are doubled. If the resulting value is greater than 9, its digits are added together. Finally, the total sum must be divisible by 10 for the card number to be considered valid.

## 🚀 Usage

No external dependencies are required.

`python
from card_number_validator import CardNumberValidator

card_number = "6037997512345678"

validator = CardNumberValidator(card_number)

if validator.validate():
    print("Valid card number")
else:
    print("Invalid card number")

## ⚠️ Important Note
This project validates whether an Iranian bank card number is structurally valid according to the card number validation algorithm. A valid result does not guarantee that the card is active, usable, or currently issued by a bank.

## 📄 License
MIT License
