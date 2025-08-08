from tkinter import *
from tkinter import ttk

# Tạo cửa sổ chính
window = Tk()
window.title("Đặt Món")
window.geometry("900x600")
window.configure(bg="lightgray")

# Tiêu đề chính
Label(window, text="ĐẶT MÓN", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").place(x=350, y=10)

# Frame chứa thông tin đặt món
frame = LabelFrame(window, text="Đặt Phòng", font=("Arial", 10, "bold"), padx=10, pady=10)
frame.place(x=10, y=50, width=400, height=300)

# Các trường nhập liệu
Label(frame, text="Mã KH:").grid(row=0, column=0, padx=5, pady=5, sticky=W)
cmb_makh = ttk.Combobox(frame, values=["Item 1", "Item 2", "Item 3"], width=20)
cmb_makh.grid(row=0, column=1, padx=5, pady=5)

Label(frame, text="Mã NV:").grid(row=1, column=0, padx=5, pady=5, sticky=W)
cmb_manv = ttk.Combobox(frame, values=["Item 1", "Item 2", "Item 3"], width=20)
cmb_manv.grid(row=1, column=1, padx=5, pady=5)

Label(frame, text="Mã SP:").grid(row=2, column=0, padx=5, pady=5, sticky=W)
cmb_masp = ttk.Combobox(frame, values=["Item 1", "Item 2", "Item 3"], width=20)
cmb_masp.grid(row=2, column=1, padx=5, pady=5)

Label(frame, text="Số lượng:").grid(row=3, column=0, padx=5, pady=5, sticky=W)
txt_soluong = Entry(frame, width=23)
txt_soluong.grid(row=3, column=1, padx=5, pady=5)

Label(frame, text="Giá tiền:").grid(row=4, column=0, padx=5, pady=5, sticky=W)
txt_giatien = Entry(frame, width=23)
txt_giatien.grid(row=4, column=1, padx=5, pady=5)

Label(frame, text="Ngày đặt:").grid(row=5, column=0, padx=5, pady=5, sticky=W)
txt_ngaydat = Entry(frame, width=23)
txt_ngaydat.grid(row=5, column=1, padx=5, pady=5)

Label(frame, text="Tổng tiền:").grid(row=6, column=0, padx=5, pady=5, sticky=W)
txt_tongtien = Entry(frame, width=23)
txt_tongtien.grid(row=6, column=1, padx=5, pady=5)

# Nút đặt món
Button(frame, text="Đặt món", width=12).grid(row=7, column=1, pady=10)

# Bảng danh sách đặt phòng
frame_ds = LabelFrame(window, text="Danh Sách Đặt Món", font=("Arial", 10, "bold"))
frame_ds.place(x=420, y=50, width=460, height=250)
columns_ds = ("Mã KH", "Mã NV", "Mã SP", "Số lượng", "Giá SP", "Ngày đặt", "Tổng tiền")
table_ds = ttk.Treeview(frame_ds, columns=columns_ds, show="headings")
for col in columns_ds:
    table_ds.heading(col, text=col)
    table_ds.column(col, width=100)
table_ds.pack(fill=BOTH, expand=True)

# Bảng loại món
frame_lp = LabelFrame(window, text="Loại Món", font=("Arial", 10, "bold"))
frame_lp.place(x=420, y=310, width=460, height=250)
columns_lp = ("Mã SP", "Tên SP", "Mã danh mục", "Tên danh mục", "Giá SP")
table_lp = ttk.Treeview(frame_lp, columns=columns_lp, show="headings")
for col in columns_lp:
    table_lp.heading(col, text=col)
    table_lp.column(col, width=100)
table_lp.pack(fill=BOTH, expand=True)

# Chạy vòng lặp chính
window.mainloop()
