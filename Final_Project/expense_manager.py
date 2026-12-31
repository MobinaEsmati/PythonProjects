import tkinter as tk
from tkinter import ttk, messagebox

list_cost = []

def add():
    name = box_name.get().strip()
    money_text = box_money.get().strip()
    group = box_group.get().strip()

    if name == "":
        messagebox.showwarning("خطا", "اسم خالی هست")
        return

    if money_text == "":
        messagebox.showwarning("خطا", "مبلغ خالی هست")
        return

    money = float(money_text)

    if money <= 0:
        messagebox.showwarning("خطا", "مبلغ باید مثبت باشه")
        return

    if group == "" or group == "انتخاب کن":
        group = "دیگر"

    item = {"name": name, "money": money, "group": group}
    list_cost.append(item)

    save()
    show()
    total()
    chart()
    report()

    box_name.delete(0, tk.END)
    box_money.delete(0, tk.END)
    messagebox.showinfo("انجام شد", "هزینه ثبت شد")


def show():
    for row in table.get_children():
        table.delete(row)

    number = 1
    for item in list_cost:
        table.insert("", tk.END, values=(
            number,
            item["name"],
            item["group"],
            f"{item['money']:,.0f}"
        ))
        number = number + 1


def total():
    s = 0
    for item in list_cost:
        s = s + item["money"]

    text = "جمع کل: " + f"{s:,.0f}" + " تومان   |   تعداد: " + str(len(list_cost))
    label_total.config(text=text)


def delete():
    selected = table.selection()
    if len(selected) == 0:
        messagebox.showwarning("خطا", "اول یک ردیف رو انتخاب کن")
        return

    row = table.item(selected[0])
    index = row["values"][0] - 1
    list_cost.pop(index)

    save()
    show()
    total()
    chart()
    report()
    messagebox.showinfo("حذف شد", "هزینه حذف شد")


def search():
    word = box_search.get().strip().lower()

    for row in table.get_children():
        table.delete(row)

    number = 1
    for item in list_cost:
        if word == "" or word in item["name"].lower() or word in item["group"].lower():
            table.insert("", tk.END, values=(
                number,
                item["name"],
                item["group"],
                f"{item['money']:,.0f}"
            ))
            number = number + 1


def chart():
    canvas.delete("all")

    if len(list_cost) == 0:
        canvas.create_text(220, 120, text="هنوز هزینه ای نیست", font=("Tahoma", 11), fill="gray")
        return

    groups = {}
    for item in list_cost:
        g = item["group"]
        if g in groups:
            groups[g] = groups[g] + item["money"]
        else:
            groups[g] = item["money"]

    big = 0
    for g in groups:
        if groups[g] > big:
            big = groups[g]

    colors = ["green", "blue", "orange", "purple", "red", "teal", "brown"]

    base_x = 20
    base_y = 20
    width = 400
    height = 200

    canvas.create_line(base_x, base_y + height, base_x + width, base_y + height, fill="gray")

    count = len(groups)
    bar_width = 40
    gap = 15
    all_width = count * bar_width + (count - 1) * gap
    start = base_x + (width - all_width) / 2

    i = 0
    for g in groups:
        value = groups[g]
        bar_height = (value / big) * height
        x1 = start + i * (bar_width + gap)
        y1 = base_y + height - bar_height
        x2 = x1 + bar_width
        y2 = base_y + height

        canvas.create_rectangle(x1, y1, x2, y2, fill=colors[i % 7], outline="white")
        canvas.create_text((x1 + x2) / 2, y1 - 10, text=f"{value/1000:.0f}K", font=("Tahoma", 8))
        canvas.create_text((x1 + x2) / 2, y2 + 12, text=g, font=("Tahoma", 8))
        i = i + 1


def report():
    if len(list_cost) == 0:
        label_report.config(text="هنوز تحلیلی نیست")
        return

    s = 0
    for item in list_cost:
        s = s + item["money"]

    avg = s / len(list_cost)

    groups = {}
    for item in list_cost:
        g = item["group"]
        if g in groups:
            groups[g] = groups[g] + item["money"]
        else:
            groups[g] = item["money"]
    top = ""
    top_value = 0
    for g in groups:
        if groups[g] > top_value:
            top_value = groups[g]
            top = g

    percent = top_value / s * 100

    text = "میانگین: " + f"{avg:,.0f}" + " تومان   |   بیشترین دسته: " + top + " (" + f"{percent:.0f}" + "%)"
    label_report.config(text=text)


def save():
    f = open("costs.txt", "w", encoding="utf-8")
    for item in list_cost:
        line = item["name"] + "," + str(item["money"]) + "," + item["group"] + "\n"
        f.write(line)
    f.close()


def load():
    try:
        f = open("costs.txt", "r", encoding="utf-8")
    except:
        return

    for line in f:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(",")
        if len(parts) == 3:
            item = {"name": parts[0], "money": float(parts[1]), "group": parts[2]}
            list_cost.append(item)
    f.close()


root = tk.Tk()
root.title("مدیریت هزینه های شخصی")
root.geometry("900x750")
root.configure(bg="#f5f5f5")

frame_top = tk.LabelFrame(root, text="افزودن هزینه جدید", bg="#f5f5f5", padx=10, pady=10)
frame_top.pack(fill="x", padx=15, pady=10)

tk.Label(frame_top, text="عنوان:", bg="#f5f5f5").grid(row=0, column=0, sticky="w")
box_name = tk.Entry(frame_top, width=22)
box_name.grid(row=0, column=1, padx=5)

tk.Label(frame_top, text="مبلغ:", bg="#f5f5f5").grid(row=0, column=2, sticky="w")
box_money = tk.Entry(frame_top, width=15)
box_money.grid(row=0, column=3, padx=5)

tk.Label(frame_top, text="دسته:", bg="#f5f5f5").grid(row=1, column=0, sticky="w", pady=5)
box_group = ttk.Combobox(frame_top, values=["خوراک", "حمل و نقل", "تفریح", "پوشاک", "قبوض", "دیگر"], width=20)
box_group.set("انتخاب کن")
box_group.grid(row=1, column=1, padx=5)

btn_add = tk.Button(frame_top, text="افزودن", bg="green", fg="white", command=add, width=15)
btn_add.grid(row=1, column=3, pady=5)

frame_tools = tk.Frame(root, bg="#f5f5f5")
frame_tools.pack(fill="x", padx=15)

tk.Label(frame_tools, text="جستجو:", bg="#f5f5f5").pack(side="right")
box_search = tk.Entry(frame_tools, width=22)
box_search.pack(side="right", padx=5)
box_search.bind("<KeyRelease>", lambda event: search())

btn_delete = tk.Button(frame_tools, text="حذف انتخاب شده", command=delete, bg="red", fg="white")
btn_delete.pack(side="left", padx=5)

frame_table = tk.Frame(root, bg="#f5f5f5")
frame_table.pack(fill="both", expand=True, padx=15, pady=10)

columns = ("#", "عنوان", "دسته", "مبلغ")
table = ttk.Treeview(frame_table, columns=columns, show="headings", height=8)

table.heading("#", text="#")
table.heading("عنوان", text="عنوان")
table.heading("دسته", text="دسته")
table.heading("مبلغ", text="مبلغ (تومان)")

table.column("#", width=40, anchor="center")
table.column("عنوان", width=250, anchor="center")
table.column("دسته", width=150, anchor="center")
table.column("مبلغ", width=180, anchor="center")

table.pack(fill="both", expand=True)

frame_chart = tk.LabelFrame(root, text="نمودار هزینه ها", bg="#f5f5f5", padx=10, pady=10)
frame_chart.pack(fill="x", padx=15, pady=5)

canvas = tk.Canvas(frame_chart, width=440, height=240, bg="white", highlightthickness=0)
canvas.pack(pady=5)

label_total = tk.Label(root, text="جمع کل: 0 تومان   |   تعداد: 0", bg="#f5f5f5", font=("Tahoma", 11, "bold"))
label_total.pack(pady=5)

label_report = tk.Label(root, text="هنوز تحلیلی نیست", bg="#f5f5f5", font=("Tahoma", 10))
label_report.pack(pady=5)

load()
show()
total()
chart()
report()

root.mainloop()