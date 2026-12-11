# DeliveryAddress Class 
# ==========================================
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def GetFullAddress(self):
        return f"City: {self.city}, Street: {self.street}, Building Number: {self.building_number}"

# ==========================================
class Shipment:
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        self.__TrackingCode = trackingCode
        self.__Description = ""
        self.__Weight = 0
        self.__DeliveryFee = 0
        self.__Destination = ""

        self.Description = description
        self.Weight = weight
        self.__set_DeliveryFee(deliveryFee)
        self.Destination = destination

    @property
    def TrackingCode(self):
        return self.__TrackingCode

    @property
    def Description(self):
        return self.__Description

    @Description.setter
    def Description(self, value):
        if value != " " and len(value) != 0:
            self.__Description = value
        else:
            print("Invalid Description: cannot be empty or whitespace.")

    @property
    def Weight(self):
        return self.__Weight

    @Weight.setter
    def Weight(self, value):
        if value > 0:
            self.__Weight = value
        else:
            print("Invalid Weight: must be greater than 0.")

    @property
    def DeliveryFee(self):
        return self.__DeliveryFee

    def __set_DeliveryFee(self, value):
        if value > 0:
            self.__DeliveryFee = value
        else:
            print("Invalid DeliveryFee: must be greater than 0.")

    @property
    def Destination(self):
        return self.__Destination

    @Destination.setter
    def Destination(self, value):
        if value != " " and len(value) != 0:
            self.__Destination = value
        else:
            print("Invalid Destination: cannot be empty or whitespace.")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5)

    def UpdateDeliveryFee(self, newFee):
        if newFee > 0:
            self.__set_DeliveryFee(newFee)
        else:
            print("New fee must be greater than 0.")

    def PrintShipment(self):
        print(f"Tracking Code: {self.TrackingCode}")
        print(f"Description  : {self.Description}")
        print(f"Weight       : {self.Weight} KG")
        print(f"Delivery Fee : {self.DeliveryFee} EGP")
        print(f"Destination  : {self.Destination}")
        print(f"Estimated Cost: {self.EstimatedCost} EGP")


# ==========================================
class StandardShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)

    def PrintShipment(self):
        print("Standard Shipment")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, extraFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.__ExtraFee = 0
        self.ExtraFee = extraFee

    @property
    def ExtraFee(self):
        return self.__ExtraFee

    @ExtraFee.setter
    def ExtraFee(self, value):
        if value >= 0:
            self.__ExtraFee = value
        else:
            print("Invalid ExtraFee: must be greater than or equal to 0.")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.ExtraFee

    def PrintShipment(self):
        print("Express Shipment")
        super().PrintShipment()
        print(f"Extra Fee    : {self.ExtraFee} EGP")


class InternationalShipment(Shipment):
    def __init__(self, trackingCode, description, weight, deliveryFee, destination, destinationCountry, customsFee):
        super().__init__(trackingCode, description, weight, deliveryFee, destination)
        self.__DestinationCountry = ""
        self.__CustomsFee = 0
        self.DestinationCountry = destinationCountry
        self.CustomsFee = customsFee

    @property
    def DestinationCountry(self):
        return self.__DestinationCountry

    @DestinationCountry.setter
    def DestinationCountry(self, value):
        if value != " " and len(value) != 0:
            self.__DestinationCountry = value
        else:
            print("Invalid DestinationCountry: cannot be empty or whitespace.")

    @property
    def CustomsFee(self):
        return self.__CustomsFee

    @CustomsFee.setter
    def CustomsFee(self, value):
        if value >= 0:
            self.__CustomsFee = value
        else:
            print("Invalid CustomsFee: must be greater than or equal to 0.")

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + (self.Weight * 5) + self.CustomsFee

    def PrintShipment(self):
        print("International Shipment")
        super().PrintShipment()
        print(f"Destination Country: {self.DestinationCountry}")
        print(f"Customs Fee  : {self.CustomsFee} EGP")


# ==========================================
class DeliveryCenter:
    __Capacity = 20

    def __init__(self, centerName=""):
        self.CenterName = centerName
        self.__Shipments = [None] * self.__Capacity

    def indexer(self, index, newShipment=None):
        if 0 <= index < self.__Capacity:
            if newShipment is None:
                return self.__Shipments[index]
            else:
                self.__Shipments[index] = newShipment
        else:
            return None

    def AddShipment(self, newShipment):
        for i in range(self.__Capacity):
            if self.__Shipments[i] is None:
                self.__Shipments[i] = newShipment
                return True
        return False

    def RemoveShipment(self, trackingCode):
        for i in range(self.__Capacity):
            if self.__Shipments[i] is not None and self.__Shipments[i].TrackingCode == trackingCode:
                self.__Shipments[i] = None
                return True
        return False

    def SearchShipment(self, trackingCode):
        for i in range(self.__Capacity):
            if self.__Shipments[i] is not None and self.__Shipments[i].TrackingCode == trackingCode:
                return self.__Shipments[i]
        return None

    def PrintAllShipments(self):
        print(f"\nDelivery Center {self.CenterName}")
        for i in range(self.__Capacity):
            shipment = self.indexer(i)
            if shipment is not None:
                shipment.PrintShipment()


# ==========================================
def main():
    
    center_name = input("Enter Delivery Center Name:")
    center = DeliveryCenter(center_name)

    print("--- Enter Standard Shipment Data ---")
    s1_code = input("Tracking Code: ")
    s1_desc = input("Description: ")
    s1_weight = float(input("Weight (KG): "))
    s1_fee = float(input("Delivery Fee (EGP): "))
    s1_dest = input("Destination: ")
    s1 = StandardShipment(s1_code, s1_desc, s1_weight, s1_fee, s1_dest)
    if center.AddShipment(s1):
        print("Shipment Added Successfully.")


    print("--- Enter Express Shipment Data ---")
    s2_code = input("Tracking Code: ")
    s2_desc = input("Description: ")
    s2_weight = float(input("Weight (KG): "))
    s2_fee = float(input("Delivery Fee (EGP): "))
    s2_dest = input("Destination: ")
    s2_extra = float(input("Extra Fee (EGP): "))
    s2 = ExpressShipment(s2_code, s2_desc, s2_weight, s2_fee, s2_dest, s2_extra)
    if center.AddShipment(s2):
        print("Shipment Added Successfully.")

    print("--- Enter International Shipment Data ---")
    s3_code = input("Tracking Code: ")
    s3_desc = input("Description: ")
    s3_weight = float(input("Weight (KG): "))
    s3_fee = float(input("Delivery Fee (EGP): "))
    s3_dest = input("Destination: ")
    s3_country = input("Destination Country: ")
    s3_customs = float(input("Customs Fee (EGP): "))
    s3 = InternationalShipment(s3_code, s3_desc, s3_weight, s3_fee, s3_dest, s3_country, s3_customs)
    if center.AddShipment(s3):
        print("Shipment Added Successfully.")

    
    center.PrintAllShipments()

    
    search_code = input("Enter tracking code to search: ")
    found_shipment = center.SearchShipment(search_code)
    if found_shipment is not None:
        print("Shipment Found:")
        found_shipment.PrintShipment()
    else:
        print("Shipment not found.")

    
    remove_code = input("Enter tracking code to remove: ")
    if center.RemoveShipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment not found.")


    print("--- Remaining Shipments ---")
    center.PrintAllShipments()

    
    print("--- DeliveryAddress Copy Behavior Demonstration ---")
    addr1 = DeliveryAddress("Cairo", "Tahrir Street", 10)
    addr2 = DeliveryAddress(addr1.city, addr1.street, addr1.building_number)
    addr2.city = "Alexandria"
    addr2.building_number = 25
    print("Original Address:", addr1.GetFullAddress())
    print("Copied & Modified Address:", addr2.GetFullAddress())

main()

