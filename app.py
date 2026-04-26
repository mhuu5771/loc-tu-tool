import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk
import os

# Cấu hình giao diện hệ thống
ctk.set_appearance_mode("Dark")  # Chế độ tối
ctk.set_default_color_theme("blue")  # Chủ đề màu xanh chuyên nghiệp

class HaToKiFTool(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Thiết lập cửa sổ chính
        self.title("HaToKi FTool")
        self.geometry("600x450")
        
        # Biến lưu trữ
        self.input_file_path = tk.StringVar()
        self.output_file = "output.txt"

        # --- GIAO DIỆN ---
        self.grid_columnconfigure(0, weight=1)

        # Tiêu đề
        self.label_title = ctk.CTkLabel(self, text="HaToKi FTool", font=ctk.CTkFont(size=24, weight="bold"))
        self.label_title.grid(row=0, column=0, padx=20, pady=20)

        # Phần 1: Chọn File
        self.file_frame = ctk.CTkFrame(self)
        self.file_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.file_frame.grid_columnconfigure(0, weight=1)

        self.entry_file = ctk.CTkEntry(self.file_frame, textvariable=self.input_file_path, placeholder_text="Chưa chọn file .txt")
        self.entry_file.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="ew")

        self.btn_browse = ctk.CTkButton(self.file_frame, text="Chọn File", width=100, command=self.browse_file)
        self.btn_browse.grid(row=0, column=1, padx=(5, 10), pady=10)

        # Phần 2: Nhập từ khóa
        self.search_frame = ctk.CTkFrame(self)
        self.search_frame.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")
        self.search_frame.grid_columnconfigure(0, weight=1)

        self.entry_keyword = ctk.CTkEntry(self.search_frame, placeholder_text="Nhập từ khóa cần tìm...")
        self.entry_keyword.grid(row=0, column=0, padx=(10, 5), pady=10, sticky="ew")

        self.btn_find = ctk.CTkButton(self.search_frame, text="FIND", width=100, fg_color="#1f6aa5", hover_color="#144870", command=self.start_filter)
        self.btn_find.grid(row=0, column=1, padx=(5, 10), pady=10)

        # Phần 3: Tiến trình & Kết quả
        self.progress_bar = ctk.CTkProgressBar(self, orientation="horizontal")
        self.progress_bar.grid(row=3, column=0, padx=20, pady=10, sticky="ew")
        self.progress_bar.set(0)

        self.label_status = ctk.CTkLabel(self, text="Sẵn sàng", font=ctk.CTkFont(size=12))
        self.label_status.grid(row=4, column=0, padx=20, pady=5)

        self.btn_open_folder = ctk.CTkButton(self, text="Mở thư mục chứa kết quả", command=self.open_result_folder, state="disabled")
        self.btn_open_folder.grid(row=5, column=0, padx=20, pady=20)

    # --- CHỨC NĂNG ---

    def browse_file(self):
        filename = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if filename:
            self.input_file_path.set(filename)
            self.label_status.configure(text="Đã chọn file.")

    def open_result_folder(self):
        path = os.path.dirname(os.path.realpath(self.output_file))
        os.startfile(path)

    def start_filter(self):
        file_path = self.input_file_path.get()
        keyword = self.entry_keyword.get().strip().lower()

        if not file_path or not os.path.exists(file_path):
            messagebox.showwarning("Cảnh báo", "Vui lòng chọn file đầu vào!")
            return
        if not keyword:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập từ khóa!")
            return

        try:
            # Lấy tổng dung lượng file để tính tiến trình (ước lượng)
            total_size = os.path.getsize(file_path)
            processed_size = 0
            
            with open(file_path, 'r', encoding='utf-8') as f_in, \
                 open(self.output_file, 'w', encoding='utf-8') as f_out:
                
                for line in f_in:
                    # Cập nhật tiến trình dựa trên kích thước dòng đã đọc
                    processed_size += len(line.encode('utf-8'))
                    self.progress_bar.set(processed_size / total_size)
                    self.update_idletasks() # Cập nhật giao diện tránh bị treo

                    if keyword in line.lower():
                        f_out.write(line)

            self.label_status.configure(text="Hoàn tất!")
            self.btn_open_folder.configure(state="normal")
            messagebox.showinfo("Thành công", "Đã tạo file output.txt thành công.")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {str(e)}")

if __name__ == "__main__":
    app = HaToKiFTool()
    app.mainloop()