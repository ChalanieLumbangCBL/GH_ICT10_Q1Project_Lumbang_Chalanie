from pyscript import document

def generate_sku(event):
    category = document.querySelector("#category").value
    product = document.querySelector("#product").value
    quantity = document.querySelector("#quantity").value
    product_code = product.upper()[:4]
    sku = category + "-" + product_code + "-" + quantity
    document.querySelector("#result").innerText = sku

def order(event):
    subtotal = 0
    if document.querySelector("#americano").checked:
        subtotal = subtotal + 99
    if document.querySelector("#spanish_latte").checked:
        subtotal = subtotal + 129
    if document.querySelector("#cold_brew").checked:
        subtotal = subtotal + 189
    if document.querySelector("#affogato").checked:
        subtotal = subtotal + 159
    if document.querySelector("#caramel_mac").checked:
        subtotal = subtotal + 129
    vat = subtotal * 0.12
    total = subtotal + vat
    document.querySelector("#subtotal").innerText = \
        "₱" + str(subtotal)
    document.querySelector("#vat").innerText = \
        "₱" + str(vat)
    document.querySelector("#total").innerText = \
        "₱" + str(total)