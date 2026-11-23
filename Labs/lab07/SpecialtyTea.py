from Tea import Tea


class SpecialtyTea(Tea):
    PRICES = {"S": 12.00, "M": 16.00, "L": 20.00}

    def __init__(self, size, name):
        super().__init__(size)
        self.name = name
        self.price = SpecialtyTea.PRICES[size]

    def getTeaDetails(self):
        details = "SPECIALTY TEA\n"
        details += "Size: {}\n".format(self.size)
        details += "Name: {}\n".format(self.name)
        details += "Price: ${:.2f}\n".format(self.price)
        return details
