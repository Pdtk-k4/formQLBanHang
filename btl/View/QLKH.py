from tkinter import *  # Nhập toàn bộ thư viện Tkinter để tạo giao diện
from tkinter import ttk

# Tạo cửa sổ chính
window = Tk()
window.title("Thông Tin Khách Hàng")  # Đặt tiêu đề cửa sổ
window.geometry("900x600")  # Đặt kích thước cửa sổ lớn hơn để hiển thị hết các cột
window.configure(bg="lightgray")  # Đặt màu nền cửa sổ

# Tiêu đề chính
Label(window, text="THÔNG TIN KHÁCH HÀNG", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").place(x=300, y=10)

# Frame chứa thông tin khách hàng
frame = LabelFrame(window, text="Thông tin khách hàng", font=("Arial", 10, "bold"), padx=10, pady=10)
frame.place(x=10, y=50, width=880, height=200)

# Các trường nhập liệu
Label(frame, text="Tên KH:").place(x=10, y=10)
txt_name = Entry(frame, width=30)
txt_name.place(x=100, y=10)

Label(frame, text="CCCD/Passport:").place(x=450, y=10)
txt_id = Entry(frame, width=30)
txt_id.place(x=550, y=10)

Label(frame, text="Mã KH:").place(x=10, y=40)
cbo_code = ttk.Combobox(frame, width=27)  # Thay đổi từ Entry sang Combobox
cbo_code['values'] = ("KH001", "KH002", "KH003")  # Danh sách mã khách hàng mẫu
cbo_code.place(x=100, y=40)

Label(frame, text="Địa chỉ:").place(x=450, y=40)
txt_address = Entry(frame, width=30)
txt_address.place(x=550, y=40)

Label(frame, text="Giới tính:").place(x=10, y=70)
gender_combobox = ttk.Combobox(frame, values=["Nam", "Nữ"], width=27)
gender_combobox.place(x=100, y=70)
gender_combobox.current(0)

Label(frame, text="Số điện thoại:").place(x=450, y=70)
txt_phone = Entry(frame, width=30)
txt_phone.place(x=550, y=70)

Label(frame, text="Ngày sinh:").place(x=10, y=100)
dob_entry = Entry(frame, width=30)
dob_entry.place(x=100, y=100)

Label(frame, text="Ghi chú:").place(x=450, y=100)
txt_note = Entry(frame, width=30)
txt_note.place(x=550, y=100)

# Các nút chức năng
Button(frame, text="Thêm", width=12).place(x=50, y=140)
Button(frame, text="Sửa", width=12).place(x=200, y=140)
Button(frame, text="Xóa", width=12).place(x=350, y=140)

# Khu vực tìm kiếm
Label(window, text="Tìm kiếm theo mã KH:").place(x=250, y=270)
search_combobox = ttk.Combobox(window, values=["KH001", "KH002", "KH003"], width=20)
search_combobox.place(x=400, y=270)
Button(window, text="Tìm Kiếm", width=12).place(x=600, y=267)

# Bảng hiển thị danh sách khách hàng
columns = ("Mã KH", "Tên KH", "Giới tính", "Ngày sinh", "CCCD/Passport", "Địa chỉ", "Số điện thoại", "Ghi chú")
customer_table = ttk.Treeview(window, columns=columns, show="headings")

for col in columns:
    customer_table.heading(col, text=col)
    customer_table.column(col, width=110)  # Điều chỉnh chiều rộng cột để hiển thị đầy đủ

customer_table.place(x=10, y=300, width=880, height=180)

# Chạy vòng lặp chính
window.mainloop()
