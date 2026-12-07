class Car:
    def __init__(self, make, model, sticker_price):
        self._make = make
        self._model = model
        self._sticker_price = sticker_price

    def make(self):
        return self._make

    def model(self):
        return self._model

    def sticker_price(self):
        return self._sticker_price

    def discount_price(self):
        return self._sticker_price * 0.90

    def display(self):
        print(f"Car: {self.make()} {self.model()}")
        print(f"  Sticker Price:  ${self.sticker_price():,.2f}")
        print(f"  Discount Price: ${self.discount_price():,.2f}")
        print("-" * 40)


class Sportcar(Car):
    def __init__(self, make, model, sticker_price, wheels="N", engine="N", interior="N"):
        super().__init__(make, model, sticker_price)
        self._wheels = wheels.upper()
        self._engine = engine.upper()
        self._interior = interior.upper()

    def SportWheels(self, value=None):
        if value is not None:
            self._wheels = value.upper()
        return 1000.00 if self._wheels == "Y" else 0.00

    def SportEngine(self, value=None):
        if value is not None:
            self._engine = value.upper()
        return 3000.00 if self._engine == "Y" else 0.00

    def SportInterior(self, value=None):
        if value is not None:
            self._interior = value.upper()
        return 2000.00 if self._interior == "Y" else 0.00

    def updated_price(self):
        return (
            self.discount_price()
            + self.SportWheels()
            + self.SportEngine()
            + self.SportInterior()
        )

    def display(self):
        print(f"Sportcar: {self.make()} {self.model()}")
        print(f"  Sticker Price:  ${self.sticker_price():,.2f}")
        print(f"  Discount Price: ${self.discount_price():,.2f}")
        print(f"  Options [Wheels={self._wheels}, Engine={self._engine}, Interior={self._interior}]")
        print(f"  Updated Price:  ${self.updated_price():,.2f}")
        print("-" * 40)


def main():
    car1 = Car("Toyota", "Camry", 28000.00)
    car2 = Car("Honda", "Accord", 30000.00)

    car1.display()
    car2.display()

    sport1 = Sportcar("Ford", "Mustang GT", 45000.00)
    sport2 = Sportcar("Chevrolet", "Corvette", 68000.00)

    combinations = [
        ("N", "N", "N"),
        ("Y", "N", "N"),
        ("N", "Y", "N"),
        ("N", "N", "Y"),
        ("Y", "Y", "N"),
        ("Y", "N", "Y"),
        ("N", "Y", "Y"),
        ("Y", "Y", "Y"),
    ]

    for w, e, i in combinations[:4]:
        sport1.SportWheels(w)
        sport1.SportEngine(e)
        sport1.SportInterior(i)
        sport1.display()

    for w, e, i in combinations[4:]:
        sport2.SportWheels(w)
        sport2.SportEngine(e)
        sport2.SportInterior(i)
        sport2.display()

    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
