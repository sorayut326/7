import tkinter as tk

def show_info():
    name = entry_name.get()
    classroom = entry_class.get()
    number = entry_number.get()
    result = f"สรยุทธ บุตรวงค์ : {name}\n5/8 : {classroom}\n14 : {number}"
    label_result.config(text=result)

# สร้างหน้าต่างหลัก
root = tk.Tk()
root.title("โปรแกรมแสดงข้อมูลนักเรียน")
root.geometry("350x300")

# ช่องกรอกข้อมูล
tk.Label(root, text="สรยุทธ บุตรวงค์:").pack()
entry_name = tk.Entry(root, font=("Arial", 12))
entry_name.pack(pady=5)

tk.Label(root, text="5/8:").pack()
entry_class = tk.Entry(root, font=("Arial", 12))
entry_class.pack(pady=5)

tk.Label(root, text="14:").pack()
entry_number = tk.Entry(root, font=("Arial", 12))
entry_number.pack(pady=5)

# ปุ่มกด
btn_show = tk.Button(root, text="แสดงข้อมูล", command=show_info, font=("Arial", 14))
btn_show.pack(pady=15)

# ป้ายข้อความสำหรับแสดงผล
label_result = tk.Label(root, text="", font=("Arial", 12), fg="blue")
label_result.pack(pady=10)

root.mainloop()
