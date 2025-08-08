from tkinter import *  # Nhập toàn bộ thư viện Tkinter để tạo giao diện

# Hàm xử lý khi nhấn nút "Đăng Nhập"
def login():
    print("Đăng nhập")  # In thông báo ra màn hình console

# Hàm xử lý khi nhấn nút "Đăng ký"
def register():
    print("Đăng ký")  # In thông báo ra màn hình console

# Hàm xử lý khi nhấn nút "Thoát"
def exit_app():
    window.destroy()  # Đóng cửa sổ giao diện

# Tạo cửa sổ chính
window = Tk()
window.title("Đăng Nhập")  # Đặt tiêu đề cửa sổ
window.geometry("550x300")  # Đặt kích thước cửa sổ rộng hơn để phù hợp với các ô nhập
window.configure(bg="lightgray")  # Đặt màu nền cửa sổ là xám nhạt

# Tạo tiêu đề "ĐĂNG NHẬP"
Label(window, text="ĐĂNG NHẬP", font=("Arial", 16, "bold"), fg="blue", bg="lightgray").pack(pady=15)

# Tạo ô nhập "Tài Khoản"
Label(window, text="Tài Khoản", bg="lightgray", font=("Arial", 12)).place(x=50, y=80)
username_entry = Entry(window, width=40)  # Mở rộng ô nhập liệu
username_entry.place(x=160, y=80)

# Tạo ô nhập "Mật khẩu"
Label(window, text="Mật khẩu", bg="lightgray", font=("Arial", 12)).place(x=50, y=120)
password_entry = Entry(window, width=40, show="*")  # Ô nhập liệu ẩn mật khẩu bằng dấu "*"
password_entry.place(x=160, y=120)

# Tạo các nút chức năng với vị trí căn chỉnh
Button(window, text="Đăng Nhập", command=login, width=12).place(x=100, y=180)  # Nút "Đăng Nhập"
Button(window, text="Thoát", command=exit_app, width=12).place(x=230, y=180)  # Nút "Thoát"
Button(window, text="Đăng ký", command=register, width=12).place(x=360, y=180)  # Nút "Đăng ký"

# Chạy vòng lặp chính để hiển thị cửa sổ
window.mainloop()