class TeaOrder:
    def __init__(self, distance):
        self.teas = []
        self.distance = distance

    def getDistance(self):
        return self.distance

    def setDistance(self, distance):
        self.distance = distance

    def addTea(self, tea):
        self.teas.append(tea)

    def getOrderDescription(self):
        description = f"******\nShipping Distance: {self.distance} miles\n"
        total = 0.0

        for tea in self.teas:
            description += tea.getTeaDetails() + "\n----\n"
            total += tea.getPrice()

        description += f"TOTAL ORDER PRICE: ${total:.2f}\n******\n"
        return description