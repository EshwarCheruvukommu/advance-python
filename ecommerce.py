class Product:
    def __init__(self,id,name,price):
        self.id = id
        self.name = name
        self.price = price

class Store:
    def __init__(self):
        self.products = [
            Product(1,"rc car","5$"),
            Product(2,"watch","20$"),
            Product(3,"Ipad","250$"),
            Product(4,"Air conditioner","100$")
        ]

        self.cart=[]

    def view_products(self):
        for product in self.products:
            print(f"{product.id}. {product.name}. {product.price}")





    

op = Store()
op.view_products()