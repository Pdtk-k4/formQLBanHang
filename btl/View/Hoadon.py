from tkinter import *
from tkinter import ttk

# Tạo cửa sổ chính
window = Tk()
window.title("Hóa Đơn")
window.geometry("900x600")
window.configure(bg="lightgray")

# Tiêu đề chính
Label(window, text="HÓA ĐƠN", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").place(x=400, y=10)

# Các trường nhập liệu
Label(window, text="Mã Hóa Đơn:", bg="lightgray").place(x=50, y=50)
cbo_mahd = ttk.Combobox(window, width=27)
cbo_mahd.place(x=150, y=50)
cbo_mahd['values'] = ["HD001", "HD002", "HD003"]  # Danh sách mã hóa đơn mẫu

Label(window, text="Mã KH:", bg="lightgray").place(x=50, y=90)
cbo_makh = ttk.Combobox(window, width=27)
cbo_makh.place(x=150, y=90)

Label(window, text="Tên Khách:", bg="lightgray").place(x=50, y=130)
txt_tenkhach = Entry(window, width=30)
txt_tenkhach.place(x=150, y=130)

Label(window, text="Ngày Thanh Toán:", bg="lightgray").place(x=500, y=50)
txt_ngaytt = Entry(window, width=30)
txt_ngaytt.place(x=650, y=50)

Label(window, text="Mã :", bg="lightgray").place(x=500, y=90)
cbo_maphong = ttk.Combobox(window, width=27)
cbo_maphong.place(x=650, y=90)

# Tổng tiền
Label(window, text="Tổng Tiền:", font=("Arial", 12, "bold"), bg="lightgray").place(x=400, y=180)
txt_tongtien = Entry(window, width=15)
txt_tongtien.place(x=500, y=180)
Label(window, text="VND", font=("Arial", 12, "bold"), bg="lightgray").place(x=630, y=180)

# Các nút chức năng
Button(window, text="Thêm Hóa Đơn", width=15).place(x=250, y=220)
Button(window, text="Sửa", width=15).place(x=400, y=220)
Button(window, text="Xóa", width=15).place(x=550, y=220)

# Bảng danh sách hóa đơn
Label(window, text="Danh Sách Hóa Đơn Chi Tiết", font=("Arial", 10, "bold"), bg="lightgray").place(x=50, y=270)
columns = ("Mã Hóa Đơn", "Mã Khách Hàng", "Ngày Tạo", "Mã sản phẩm", "Tổng Tiền")
table = ttk.Treeview(window, columns=columns, show="headings")

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=160)

table.place(x=50, y=300, width=800, height=250)

# Chạy vòng lặp chính
window.mainloop()
