print("\n")
class IntegerToRoman:
    def __init__(self):
  

        self.value_map = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]

    def convert(self, number):
        """Convert an integer to a Roman numeral."""
        if not (0 < number < 4000):
            raise ValueError("Number must be between 1 and 3999")

        result = ""
        for (arabic, roman) in self.value_map:
            while number >= arabic:
                result += roman
                number -= arabic
        return result


if __name__ == "__main__":
    converter = IntegerToRoman()
    num = int(input("Enter an integer (1-3999): "))
    print("\n")
    print(f"Roman numeral: {converter.convert(num)}")
print("\n")