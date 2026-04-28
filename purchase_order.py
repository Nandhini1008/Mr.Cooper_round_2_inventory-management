class Purchase_Order:
    status = "Consideration"
    def __init__(self, poid, supplierid, items):
        self.poid = poid
        self.supplierid = supplierid
        self.items = items
    def approve(self):
        approvedDate = "28-04-2026"
        Purchase_Order.status = "Approved"
        self.items.append(approvedDate)
        print("Product is approved on", self.items[-1])
    
    
