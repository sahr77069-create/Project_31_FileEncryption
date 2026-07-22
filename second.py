import tkinter as tk

from tkinter import messagebox

import sqlite3



conn = sqlite3.connect("ecommerce.db")

cursor = conn.cursor()



cursor.execute("""

create table if not exists cart(

    id integer primary key autoincrement,

    product_name text,

    quantity integer,

    price integer

)

""")

conn.commit()



root = tk.Tk()

root.geometry("450x400")

root.title("E-Commerce App")



catalog_frame = tk.Frame(root)

checkout_frame = tk.Frame(root)



laptop_qty = tk.StringVar(value="0")

headphones_qty = tk.StringVar(value="0")

smartwatch_qty = tk.StringVar(value="0")



def go_to_checkout():

    cursor.execute("delete from cart")

    conn.commit()

    

    if int(laptop_qty.get()) > 0:

        cursor.execute("insert into cart (product_name, quantity, price) values (?, ?, ?)", ("Laptop", int(laptop_qty.get()), 999))

    if int(headphones_qty.get()) > 0:

        cursor.execute("insert into cart (product_name, quantity, price) values (?, ?, ?)", ("Headphones", int(headphones_qty.get()), 99))

    if int(smartwatch_qty.get()) > 0:

        cursor.execute("insert into cart (product_name, quantity, price) values (?, ?, ?)", ("Smartwatch", int(smartwatch_qty.get()), 199))

    conn.commit()



    for widget in checkout_frame.winfo_children():

        widget.destroy()



    tk.Label(checkout_frame, text="Checkout Summary", font=("arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)



    cursor.execute("select * from cart")

    items = cursor.fetchall()

    

    total_cost = 0

    current_row = 1

    

    for item in items:

        name = item[1]

        qty = item[2]

        price = item[3]

        item_total = qty * price

        total_cost += item_total

        

        tk.Label(checkout_frame, text=f"{name} (x{qty})").grid(row=current_row, column=0, sticky="w", pady=5)

        tk.Label(checkout_frame, text=f"${item_total}").grid(row=current_row, column=1, sticky="e", pady=5)

        current_row += 1



    if total_cost == 0:

        tk.Label(checkout_frame, text="Your cart is empty").grid(row=current_row, column=0, columnspan=2, pady=10)

        current_row += 1



    tk.Label(checkout_frame, text="Total Price:", font=("arial", 12, "bold")).grid(row=current_row, column=0, sticky="w", pady=10)

    tk.Label(checkout_frame, text=f"${total_cost}", font=("arial", 12, "bold")).grid(row=current_row, column=1, sticky="e", pady=10)

    current_row += 1



    tk.Button(checkout_frame, text="Back", command=back, width=12).grid(row=current_row, column=0, pady=10)

    tk.Button(checkout_frame, text="Pay", command=place_order, width=12).grid(row=current_row, column=1, pady=10)



    catalog_frame.pack_forget()

    checkout_frame.pack()



def back():

    checkout_frame.pack_forget()

    catalog_frame.pack()



def place_order():

    cursor.execute("delete from cart")

    conn.commit()

    messagebox.showinfo("Success", "Order placed and DB cleared!")

    laptop_qty.set("0")

    headphones_qty.set("0")

    smartwatch_qty.set("0")

    back()





tk.Label(catalog_frame, text="Product Catalog", font=("arial", 14, "bold")).grid(row=0, column=0, columnspan=3, pady=10)



tk.Label(catalog_frame, text="Product", font=("arial", 10, "bold")).grid(row=1, column=0, sticky="w")

tk.Label(catalog_frame, text="Price", font=("arial", 10, "bold")).grid(row=1, column=1)

tk.Label(catalog_frame, text="Quantity", font=("arial", 10, "bold")).grid(row=1, column=2)



prod1_frame = tk.Frame(catalog_frame)

prod1_frame.grid(row=2, column=0, pady=5, sticky="w")

canvas1 = tk.Canvas(prod1_frame, width=30, height=30, bg="blue")

canvas1.pack(side="left", padx=(0, 10))

tk.Label(prod1_frame, text="Laptop").pack(side="left")

tk.Label(catalog_frame, text="$999").grid(row=2, column=1, padx=20)

tk.Spinbox(catalog_frame, from_=0, to=10, width=5, textvariable=laptop_qty).grid(row=2, column=2)



prod2_frame = tk.Frame(catalog_frame)

prod2_frame.grid(row=3, column=0, pady=5, sticky="w")

canvas2 = tk.Canvas(prod2_frame, width=30, height=30, bg="green")

canvas2.pack(side="left", padx=(0, 10))

tk.Label(prod2_frame, text="Headphones").pack(side="left")

tk.Label(catalog_frame, text="$99").grid(row=3, column=1, padx=20)

tk.Spinbox(catalog_frame, from_=0, to=10, width=5, textvariable=headphones_qty).grid(row=3, column=2)



prod3_frame = tk.Frame(catalog_frame)

prod3_frame.grid(row=4, column=0, pady=5, sticky="w")

canvas3 = tk.Canvas(prod3_frame, width=30, height=30, bg="red")

canvas3.pack(side="left", padx=(0, 10))

tk.Label(prod3_frame, text="Smartwatch").pack(side="left")

tk.Label(catalog_frame, text="$199").grid(row=4, column=1, padx=20)

tk.Spinbox(catalog_frame, from_=0, to=10, width=5, textvariable=smartwatch_qty).grid(row=4, column=2)



tk.Button(catalog_frame, text="Go to Checkout", command=go_to_checkout, width=16).grid(row=5, column=0, columnspan=3, pady=20)



catalog_frame.pack(pady=20)

root.mainloop()