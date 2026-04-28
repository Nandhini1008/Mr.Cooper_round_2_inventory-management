from product import Product
from goods_received import Goods_received
currentStock = []
reorderlevel = 1
grnID = 0
product1 = Product(123, "Product 1", 1, 200, reorderlevel=reorderlevel, currentStock=currentStock, supplierId=100)
product1.updateStock(123, "Product 1", 1, 200, 4567)
if currentStock != []:
    goods = Goods_received(currentStock[-1])
    grnID += 1
    goods.record(grnID)