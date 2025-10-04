cart=[]

def add_to_cart(item):
    global cart
    found = False
    for cart_item in cart:
        if cart_item["name"] == item:
            cart_item["qty"] +=1
            found = True

    if not found:
        cart.append({"name":item,"qty":1})


def showCart():
    print(cart)