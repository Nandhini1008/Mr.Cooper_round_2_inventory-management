class Goods_received:
    def __init__(self, receivedItems):
        self.receivedItems = receivedItems
        print(self.receivedItems)
    def record(self, grnID):
        self.grnID = grnID
        self.receivedItems.append(self.grnID)
        print(f"Recorded : {self.receivedItems} with assigning of Goods_recevied_id {self.grnID}")
    