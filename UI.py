import tkinter as tk
from tkinter import messagebox

def calculate_area():
    try:
        base = float(entry_base.get())
        height = float(entry_height.get())
        area = 0.5 * base * height
        label_result.config(text=f"พื้นที่สามเหลี่ยม = {area:.2f}")
    except ValueError:
        messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกตัวเลขที่ถูกต้อง")

root = tk.Tk()
root.title("คำนวณพื้นที่สามเหลี่ยม")
root.geometry("300x200")

label_base = tk.Label(root, text="ฐาน:")
label_base.pack()
entry_base = tk.Entry(root)
entry_base.pack()

label_height = tk.Label(root, text="สูง:")
label_height.pack()
entry_height = tk.Entry(root)
entry_height.pack()

btn_calculate = tk.Button(root, text="คำนวณ", command=calculate_area)
btn_calculate.pack(pady=10)

label_result = tk.Label(root, text="")
label_result.pack()

root.mainloop()