class CardNumberValidator:
    def __init__(self, card_number: str):
        self.card_number = card_number

    def validate(self) -> bool:
        if not self.card_number.isdigit():
            return False

        if len(self.card_number) != 16:
            return False
        total = 0

        for index, digit in enumerate(reversed(self.card_number)):
            digit = int(digit)

            if index % 2 == 1:
                digit *= 2

                if digit > 9:
                    digit = (digit // 10) + (digit % 10)

            total += digit

        if  total % 10 == 0 :
            return True

        return False


