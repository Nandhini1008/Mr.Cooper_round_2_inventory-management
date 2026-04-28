from supplier import Supplier
class Product:
    catalog = ["Product 1", "Product2", "Product3"]
    def __init__(self, sku, name, category, unit, reorderlevel, currentStock, supplierId):
        self.sku = sku
        self.name = name
        self.category = category
        self.unit = unit
        self.reorderlevel = reorderlevel
        self.currentStock = currentStock
        self.supplierId = supplierId
    def updateStock(self, sku, name, category, unit, supplierid):
        if self.name not in Product.catalog:
            print("Register new product, product not in catalog")
        else:
            print(f"Updated stock with {self.sku} named as {self.name} under the category {self.category} for {self.unit} units")
            self.currentStock.append([self.sku, self.name, self.category, self.unit])
            sup = Supplier(self.currentStock[-1])
            sup.createPO(self.supplierId)
    def isLowStock(self, currentStock):
        if currentStock == None:
            self.updateStock(self.sku, self.name, self.category, self.unit)
        else:
            pass
    def getStockHistory(self):
        pass
