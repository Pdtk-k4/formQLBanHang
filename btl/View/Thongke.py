from tkinter import *
from tkinter import ttk

# Tạo cửa sổ chính
window = Tk()
window.title("Thống Kê")  # Đặt tiêu đề cửa sổ
window.geometry("900x600")  # Đặt kích thước cửa sổ
window.configure(bg="lightgray")  # Đặt màu nền cửa sổ

# Tiêu đề chính
Label(window, text="THỐNG KÊ", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").place(x=400, y=10)

# Ô nhập tháng, năm
Label(window, text="Tháng", bg="lightgray").place(x=200, y=50)
txt_month = Entry(window, width=10)
txt_month.place(x=250, y=50)

Label(window, text="Năm", bg="lightgray").place(x=350, y=50)
txt_year = Entry(window, width=10)
txt_year.place(x=380, y=50)

Button(window, text="Chọn", width=10).place(x=500, y=48)

# Bảng hiển thị thống kê
columns = ("Mã Hóa Đơn", "Mã KH", "Ngày Tạo", "Tổng Tiền")
table = ttk.Treeview(window, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=200)

table.place(x=50, y=100, width=800, height=400)

# Tổng doanh thu
Label(window, text="Tổng doanh thu", bg="lightgray").place(x=600, y=520)
txt_total = Entry(window, width=15)
txt_total.place(x=720, y=520)
txt_total.insert(0, "0")

# Chạy vòng lặp chính
window.mainloop()
