import copy


class DeliveryAddress:
    def __init__(self, city: str, street: str, building_number: int):
        self.City = city.strip()
        self.Street = street.strip()
        self.BuildingNumber = building_number

    def GetFullAddress(self) -> str:
        return f"{self.BuildingNumber} {self.Street}, {self.City}"


class Shipment:
    def __init__(self, tracking_code: str, description: str, weight: float, delivery_fee: float, destination: DeliveryAddress):
        self.__trackingCode = tracking_code.strip()
        self.__description = ""
        self.__weight = 0.0
        self.__deliveryFee = 0.0
        self.__destination = None

        self.Description = description
        self.Weight = weight
        self.UpdateDeliveryFee(delivery_fee)
        self.Destination = destination

    # TrackingCode (read-only)
    @property
    def TrackingCode(self) -> str:
        return self.__trackingCode

    # Description (read/write with validation)
    @property
    def Description(self) -> str:
        return self.__description

    @Description.setter
    def Description(self, value: str):
        if value and value.strip() != "":
            self.__description = value.strip()
        else:
            raise ValueError("Description cannot be empty.")

    # Weight (read/write with validation)
    @property
    def Weight(self) -> float:
        return self.__weight

    @Weight.setter
    def Weight(self, value: float):
        if value > 0:
            self.__weight = value
        else:
            raise ValueError("Weight must be greater than 0.")

    # DeliveryFee (public getter, private setter)
    @property
    def DeliveryFee(self) -> float:
        return self.__deliveryFee

    def __SetDeliveryFee(self, value: float):
        self.__deliveryFee = value

    # Destination (read/write)
    @property
    def Destination(self) -> DeliveryAddress:
        return self.__destination

    @Destination.setter
    def Destination(self, value: DeliveryAddress):
        if not isinstance(value, DeliveryAddress):
            raise TypeError("Destination must be a DeliveryAddress instance.")
        self.__destination = value

    # EstimatedCost (calculated property)
    @property
    def EstimatedCost(self) -> float:
        return self.__deliveryFee + (self.__weight * 5)

    def UpdateDeliveryFee(self, newFee: float):
        if newFee > 0:
            self.__SetDeliveryFee(newFee)
        else:
            raise ValueError("Delivery fee must be greater than 0.")

    def PrintShipment(self):
        print(f"Tracking Code : {self.TrackingCode}")
        print(f"Description   : {self.Description}")
        print(f"Weight        : {self.Weight} KG")
        print(f"Delivery Fee  : {self.DeliveryFee} EGP")
        print(f"Destination   : {self.Destination.GetFullAddress()}")
        print(f"Estimated Cost: {self.EstimatedCost} EGP")


class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        self.__shipments = [None] * self.CAPACITY

    # Indexer (__getitem__ & __setitem__)
    def __getitem__(self, index: int):
        if 0 <= index < self.CAPACITY:
            return self.__shipments[index]
        return None

    def __setitem__(self, index: int, shipment: Shipment):
        if 0 <= index < self.CAPACITY:
            self.__shipments[index] = shipment

    def AddShipment(self, shipment: Shipment) -> bool:
        for i in range(self.CAPACITY):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


def read_positive_float(prompt: str) -> float:
    while True:
        try:
            val = float(input(prompt))
            if val > 0:
                return val
            print("Please enter a value greater than 0.")
        except ValueError:
            print("Invalid number. Please try again.")


def read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid integer. Please try again.")


def read_non_empty_str(prompt: str) -> str:
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("Input cannot be empty. Please try again.")


def main():
    center = DeliveryCenter()
    added_count = 0

    # Read 3 shipments from the user
    for i in range(1, 4):
        print(f"\n--- Enter Shipment {i} Data ---")
        code = read_non_empty_str("Tracking Code: ")
        description = read_non_empty_str("Description: ")
        weight = read_positive_float("Weight (KG): ")
        fee = read_positive_float("Delivery Fee (EGP): ")
        city = read_non_empty_str("City: ")
        street = read_non_empty_str("Street: ")
        building = read_int("Building Number: ")

        address = DeliveryAddress(city, street, building)
        shipment = Shipment(code, description, weight, fee, address)

        if center.AddShipment(shipment):
            print("Shipment added successfully.")
            added_count += 1
        else:
            print("Delivery center is full.")

    # Print all shipments using the indexer
    print("\n--- All Shipments ---")
    for i in range(added_count):
        item = center[i]
        if item is not None:
            item.PrintShipment()
            print("-" * 25)

    # Search for a shipment by tracking code
    search_code = input("\nEnter a tracking code to search: ").strip()
    found = False
    for i in range(added_count):
        item = center[i]
        if item is not None and item.TrackingCode == search_code:
            print("\nShipment found:")
            item.PrintShipment()
            found = True
            break

    if not found:
        print("Shipment not found.")

    # Demonstrate DeliveryAddress copy behavior
    if added_count > 0 and center[0] is not None:
        print("\n--- DeliveryAddress Copy ---")
        address1 = center[0].Destination
        address2 = copy.copy(address1)

        address2.City = read_non_empty_str("Enter a new city for the copy: ")
        address2.Street = read_non_empty_str("Enter a new street for the copy: ")
        address2.BuildingNumber = read_int("Enter a new building number for the copy: ")

        print("Original:", address1.GetFullAddress())
        print("Copy    :", address2.GetFullAddress())


if __name__ == "__main__":
    main()
