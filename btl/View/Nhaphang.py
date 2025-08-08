from tkinter import *
from tkinter import ttk

# Tạo cửa sổ chính
window = Tk()
window.title("Nhập Hàng")
window.geometry("900x600")
window.configure(bg="lightgray")

# Tiêu đề chính
Label(window, text="NHẬP HÀNG", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").place(x=380, y=10)

# Các trường nhập liệu
Label(window, text="Mã Nhập Hàng:", bg="lightgray").place(x=50, y=50)
cbo_ma_nhaphang = ttk.Combobox(window, width=27)
cbo_ma_nhaphang['values'] = ("NH001", "NH002", "NH003")
cbo_ma_nhaphang.place(x=180, y=50)

Label(window, text="Mã Nhân Viên:", bg="lightgray").place(x=50, y=90)
cbo_tennv = ttk.Combobox(window, width=27)
cbo_tennv['values'] = ("Nguyễn Văn A", "Trần Thị B", "Lê Văn C")
cbo_tennv.place(x=180, y=90)

Label(window, text="Mã NCC:", bg="lightgray").place(x=50, y=130)
txt_ma_ncc = Entry(window, width=30)
txt_ma_ncc.place(x=180, y=130)

Label(window, text="Nhà Cung Cấp:", bg="lightgray").place(x=50, y=170)
txt_nhacc = Entry(window, width=30)
txt_nhacc.place(x=180, y=170)

Label(window, text="Ngày Nhập:", bg="lightgray").place(x=500, y=50)
txt_ngaynhap = Entry(window, width=30)
txt_ngaynhap.place(x=650, y=50)

Label(window, text="Mã Sản Phẩm:", bg="lightgray").place(x=500, y=90)
cbo_sanpham = ttk.Combobox(window, width=27)  # Thay đổi từ Entry sang Combobox
cbo_sanpham['values'] = ("SP001", "SP002", "SP003", "SP004")  # Danh sách mã sản phẩm mẫu
cbo_sanpham.place(x=650, y=90)

Label(window, text="Số Lượng:", bg="lightgray").place(x=500, y=130)
txt_soluong = Entry(window, width=30)
txt_soluong.place(x=650, y=130)

Label(window, text="Tổng Tiền:", font=("Arial", 12, "bold"), bg="lightgray").place(x=500, y=170)
txt_tongtien = Entry(window, width=15)
txt_tongtien.place(x=650, y=170)
Label(window, text="VND", font=("Arial", 12, "bold"), bg="lightgray").place(x=780, y=170)

# Các nút chức năng
Button(window, text="Thêm", width=15).place(x=250, y=220)
Button(window, text="Sửa", width=15).place(x=400, y=220)
Button(window, text="Xóa", width=15).place(x=550, y=220)

# Tìm kiếm
Label(window, text="Tìm Kiếm Theo Mã Nhập Hàng", font=("Arial", 10, "bold"), bg="lightgray").place(x=50, y=270)
cbo_search = ttk.Combobox(window, width=27)
cbo_search.place(x=250, y=270)
Button(window, text="Tìm Kiếm", width=15).place(x=500, y=270)

# Bảng danh sách nhập hàng
Label(window, text="Danh Sách Nhập Hàng", font=("Arial", 10, "bold"), bg="lightgray").place(x=50, y=300)

columns = ("Mã Nhập Hàng", "Mã NV", "Mã NCC", "Nhà CC", "Ngày Nhập", "Mã Sản Phẩm", "Số Lượng", "Tổng Tiền")
table = ttk.Treeview(window, columns=columns, show="headings")

# Định nghĩa các cột
for col in columns:
    table.heading(col, text=col)
    table.column(col, width=110)

table.place(x=50, y=330, width=800, height=150)

# Chạy vòng lặp chính
window.mainloop()
