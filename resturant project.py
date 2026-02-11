# food = ["pizza" , "burger" , "basta" , "dounts"]
# food[-1] = "sandwich"
# print(food)
# colors = []
# colors.append("red")
# colors.append("blue")
# colors.append("black")
# colors.append("white")
# print(colors)

import tkinter as tk
from tkinter import messagebox, filedialog
from datetime import datetime

menu = {
    "Food": {
        "Pizza": 120,
        "Cheese Burger": 90,
        "Chicken Burger": 95,
        "Pasta": 100,
        "Hot Dog": 70
    },
    "Fries": {
        "French Fries": 40,
        "Cheese Fries": 55,
        "Spicy Fries": 50
    },
    "Sauces": {
        "Ketchup": 5,
        "Mayonnaise": 5,
        "BBQ Sauce": 7,
        "Cheese Sauce": 10
    },
    "Drinks": {
        "Cola": 20,
        "Pepsi": 20,
        "Sprite": 20,
        "Water": 10,
        "Orange Juice": 25
    }
}

order = {}

def add_order():
    category = category_var.get()
    item = item_var.get()

    try:
        qty = int(qty_entry.get())
        if qty <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Error", "Enter valid quantity")
        return

    price = menu[category][item]

    if item in order:
        order[item]["qty"] += qty
    else:
        order[item] = {"qty": qty, "price": price}

    update_listbox()
    qty_entry.delete(0, tk.END)

def update_listbox():
    order_list.delete(0, tk.END)
    for item, data in order.items():
        order_list.insert(
            tk.END, f"{item} ({data['price']} EGP) x{data['qty']} = {data['qty'] * data['price']} EGP"
        )

def clear_order():
    order.clear()
    order_list.delete(0, tk.END)
    messagebox.showinfo("Cleared", "Order cleared")

def show_bill(save=False):
    if not order:
        messagebox.showwarning("Empty", "Order is empty")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    bill = "7agog Restaurants\n"
    bill += f"Date & Time: {now}\n\n"
    total = 0

    for item, data in order.items():
        line_total = data["qty"] * data["price"]
        bill += f"{item} x{data['qty']} = {line_total} EGP\n"
        total += line_total

    tax = total * 0.14
    final = total + tax

    bill += "\n----------------\n"
    bill += f"Subtotal: {total} EGP\n"
    bill += f"Tax: {tax:.2f} EGP\n"
    bill += f"Total: {final:.2f} EGP\n"

    if save:
        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )
        if path:
            with open(path, "w") as f:
                f.write(bill)
            messagebox.showinfo("Saved", "Bill saved successfully")
    else:
        messagebox.showinfo("Bill", bill)

def update_items(*args):
    category = category_var.get()
    items = list(menu[category].keys())
    item_var.set(items[0])
    item_menu["menu"].delete(0, "end")
    for i in items:
        price = menu[category][i]
        item_menu["menu"].add_command(
            label=f"{i} ({price} EGP)", command=lambda value=i: item_var.set(value)
        )

# GUI
root = tk.Tk()
root.title("7agog Restaurants")
root.geometry("480x580")

tk.Label(root, text="Welcome to 7agog Restaurants", font=("Arial", 16, "bold")).pack(pady=10)

category_var = tk.StringVar(value="Food")
tk.Label(root, text="Category").pack()
tk.OptionMenu(root, category_var, *menu.keys(), command=update_items).pack()

item_var = tk.StringVar()
item_menu = tk.OptionMenu(root, item_var, "")
item_menu.pack()
update_items()

tk.Label(root, text="Quantity").pack()
qty_entry = tk.Entry(root)
qty_entry.pack()

tk.Button(root, text="Add to Order", command=add_order).pack(pady=5)

tk.Label(root, text="Your Order").pack()
order_list = tk.Listbox(root, width=50, height=10)
order_list.pack(pady=5)

tk.Button(root, text="Generate Bill", command=show_bill).pack(pady=5)
tk.Button(root, text="Save Bill", command=lambda: show_bill(save=True)).pack(pady=5)
tk.Button(root, text="Clear Order", command=clear_order).pack(pady=5)

root.mainloop()

  