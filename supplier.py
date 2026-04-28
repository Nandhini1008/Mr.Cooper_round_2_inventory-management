from purchase_order import Purchase_Order
class Supplier:
    poid = 100
    def __init__(self, products):
        self.products = products
    def createPO(self, supplierID):
        self.supplierID = supplierID
        Supplier.poid += 10
        self.products.append(self.poid)
        print(f"Created the PO for the {self.products[1]} to the supplier {self.supplierID} with PO ID : {Supplier.poid}")
        order = Purchase_Order(Supplier.poid, self.supplierID, self.products)
        order.approve()
    def getDeliveryHistory(self, leadTimeDays, status):
        if self.status == "Approved":
            print(f"Delivery to be done within {self.leadTimeDays}")
        else:
            pass