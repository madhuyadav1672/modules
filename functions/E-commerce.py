def calculate_total_amount(price,quality,gst_rate=0.18):
    subtotal = price * quality
    gst_amount = subtotal * gst_rate
    total_amount = subtotal + gst_amount
    return total_amount
#example
price = 500
quality =3
total=calculate_total_amount(price,quatity)
print("total amount(with GST):",total)

