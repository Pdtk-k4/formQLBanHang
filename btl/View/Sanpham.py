from tkinter import *  # Nhập toàn bộ thư viện Tkinter để tạo giao diện
from tkinter import ttk

# Tạo cửa sổ chính
window = Tk()
window.title("Sản Phẩm")  # Đặt tiêu đề cửa sổ
window.geometry("900x600")  # Đặt kích thước cửa sổ lớn hơn để hiển thị hết các cột
window.configure(bg="lightgray")  # Đặt màu nền cửa sổ

# Tiêu đề chính
Label(window, text="SẢN PHẨM", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").place(x=300, y=10)

# Frame chứa thông tin sản phẩm
frame = LabelFrame(window, text="Thông tin sản phẩm", font=("Arial", 10, "bold"), padx=10, pady=10)
frame.place(x=10, y=50, width=880, height=200)

# Các trường nhập liệu
Label(frame, text="Mã sản phẩm:").place(x=10, y=10)
cb_masp = ttk.Combobox(frame, values=["SP001", "SP002", "SP003"], width=27)  # Chuyển sang Combobox
cb_masp.place(x=150, y=10)

Label(frame, text="Mã danh mục SP:").place(x=450, y=10)
cb_madanhmuc = ttk.Combobox(frame, values=["DM001", "DM002", "DM003"], width=27)  # Chuyển sang Combobox
cb_madanhmuc.place(x=600, y=10)

Label(frame, text="Tên sản phẩm:").place(x=10, y=40)
txt_tensp = Entry(frame, width=30)
txt_tensp.place(x=150, y=40)

Label(frame, text="Tên danh mục SP:").place(x=450, y=40)
txt_tendanhmuc = Entry(frame, width=30)
txt_tendanhmuc.place(x=600, y=40)

Label(frame, text="Giá sản phẩm:").place(x=10, y=70)
txt_gia = Entry(frame, width=30)
txt_gia.place(x=150, y=70)

# Các nút chức năng
Button(frame, text="Thêm", width=12).place(x=250, y=120)
Button(frame, text="Sửa", width=12).place(x=400, y=120)
Button(frame, text="Xóa", width=12).place(x=550, y=120)

# Khu vực tìm kiếm
Label(window, text="Tìm kiếm theo mã SP:").place(x=250, y=270)
search_combobox = ttk.Combobox(window, values=["SP001", "SP002", "SP003"], width=20)
search_combobox.place(x=400, y=270)
Button(window, text="Tìm Kiếm", width=12).place(x=600, y=267)

# Bảng hiển thị danh sách sản phẩm
columns = ("Mã SP", "Tên SP", "Mã danh mục", "Tên danh mục", "Giá SP")
product_table = ttk.Treeview(window, columns=columns, show="headings")

for col in columns:
    product_table.heading(col, text=col)
    product_table.column(col, width=150)  # Điều chỉnh chiều rộng cột để hiển thị đầy đủ

product_table.place(x=10, y=300, width=880, height=180)

# Chạy vòng lặp chính
window.mainloop()
