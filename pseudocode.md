// Khởi tạo các biến toàn cục lưu trữ dữ liệu đơn hàng
KHỞI_TẠO global_sender_name = ""
KHỞI_TẠO global_sender_phone = ""
KHỞI_TẠO global_pickup_address = ""
KHỞI_TẠO global_receiver_name = ""
KHỞI_TẠO global_receiver_phone = ""
KHỞI_TẠO global_delivery_address = ""
KHỞI_TẠO global_order_code = ""
KHỞI_TẠO global_order_notes = ""

HÀM main():
    VÒNG LẶP VÔ HẠN (True):
        HIỂN_THỊ "============================================="
        HIỂN_THỊ "|     HE THONG QUAN LY DON HANG GRABEXPRESS |"
        HIỂN_THỊ "============================================="
        HIỂN_THỊ "| 1. Nhap va phan tich thong tin don hang   |"
        HIỂN_THỊ "| 2. Chuan hoa ma don hang                  |"
        HIỂN_THỊ "| 3. An so dien thoai khach hang            |"
        HIỂN_THỊ "| 4. Tim kiem va thay the tu khoa ghi chu   |"
        HIỂN_THỊ "| 5. Thoat chuong trinh                     |"
        HIỂN_THỊ "============================================="
        
        NHẬP user_choice TỪ BÀN PHÍM VÀ CẮT KHOẢNG TRẮNG
        
        // Bẫy 6: Nhập lựa chọn không phải là số
        NẾU user_choice KHÔNG PHẢI LÀ CHỮ SỐ THÌ:
            HIỂN_THỊ "Loi: Lua chon khong hop le va yeu cau nhap lai."
            TIẾP_TỤC VÒNG LẶP (continue)
        HẾT NẾU
        
        CHUYỂN_ĐỔI choice = INT(user_choice)
        
        // Bẫy 5: Nhập lựa chọn ngoài khoảng 1-5
        NẾU choice < 1 HOẶC choice > 5 THÌ:
            HIỂN_THỊ "Loi: Lua chon khong hop le va yeu cau nhap lai."
            TIẾP_TỤC VÒNG LẶP (continue)
        HẾT NẾU
        
        // CHỨC NĂNG 1: NHẬP VÀ THỐNG KÊ DỮ LIỆU
        NẾU choice == 1 THÌ:
            HIỂN_THỊ "--- Chuc nang 1: Nhap du lieu don hang va xem bao cao thong ke ---"
            NHẬP input_s_name, input_s_phone, input_pickup, input_r_name, input_r_phone, input_delivery, input_notes
            
            // Bẫy 1: Các trường dữ liệu rỗng
            NẾU input_s_name RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "Ten nguoi gui khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            NẾU input_s_phone RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "So dien thoai nguoi gui khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            NẾU input_pickup RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "Dia chi lay hang khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            NẾU input_r_name RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "Ten nguoi nhan khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            NẾU input_r_phone RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "So dien thoai nguoi nhan khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            NẾU input_delivery RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "Dia chi giao hang khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            NẾU input_notes RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "Ghi chu giao hang khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            // Lưu dữ liệu vào biến toàn cục
            global_sender_name = input_s_name
            global_sender_phone = input_s_phone
            global_pickup_address = input_pickup
            global_receiver_name = input_r_name
            global_receiver_phone = input_r_phone
            global_delivery_address = input_delivery
            global_order_notes = input_notes
            
            HIỂN_THỊ "BAO CAO THONG KE CHI TIET DON HANG:"
            HIỂN_THỊ "Ten nguoi gui sau khi chuan hoa: " + VIẾT_HOA_TỪNG_TỪ(CẮT_KHOẢNG_TRẮNG(global_sender_name))
            HIỂN_THỊ "Ten nguoi nhan sau khi chuan hoa: " + VIẾT_HOA_TỪNG_TỪ(CẮT_KHOẢNG_TRẮNG(global_receiver_name))
            
            KHỞI_TẠO clean_pickup = CHUẨN_HÓA_KHOẢNG_TRẮNG_GIỮA(global_pickup_address)
            HIỂN_THỊ "Dia chi lay hang sau khi chuan hoa khoang trang: " + clean_pickup
            
            KHỞI_TẠO clean_delivery = CHUẨN_HÓA_KHOẢNG_TRẮNG_GIỮA(global_delivery_address)
            HIỂN_THỊ "Dia chi giao hang sau khi chuan hoa khoang trang: " + clean_delivery
            
            HIỂN_THỊ "Ghi chu giao hang sau khi loai bo khoang trang dau va cuoi: " + CẮT_KHOẢNG_TRẮNG(global_order_notes)
            HIỂN_THỊ "Do dai ghi chu giao hang: " + ĐỘ_DÀI(global_order_notes)
            
            KHỞI_TẠO word_count = ĐẾM_SỐ_TỪ(global_order_notes)
            HIỂN_THỊ "So luong tu trong ghi chu giao hang: " + word_count
            HIỂN_THỊ "Ghi chu giao hang dang chu thuong: " + CHUYỂN_CHỮ_THƯỜNG(global_order_notes)
            HIỂN_THỊ "Ghi chu giao hang dang chu hoa: " + CHUYỂN_CHỮ_HOA(global_order_notes)
            
        // CHỨC NĂNG 2: CHUẨN HÓA MÃ ĐƠN HÀNG
        SANG NẾU choice == 2 THÌ:
            HIỂN_THỊ "--- Chuc nang 2: Chuan hoa ma don hang ---"
            NẾU global_sender_name RỖNG THÌ:
                HIỂN_THỊ "Canh bao: Vui long chay Chuc nang 1 de nhap khoi tao don hang truoc!"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            NHẬP input_code TỪ BÀN PHÍM
            NẾU input_code RỖNG HOẶC CHỈ CHỨA KHOẢNG TRẮNG THÌ:
                HIỂN_THỊ "Ma don hang khong duoc bo trong"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            global_order_code = input_code
            HIỂN_THỊ "Ma don hang ban dau: " + global_order_code
            
            KHỞI_TẠO words_list = TÁCH_TỪ_THEO_KHOẢNG_TRẮNG(CẮT_KHOẢNG_TRẮNG(global_order_code))
            KHỞI_TẠO normalized_code = CHUYỂN_CHỮ_HOA(NỐI_CHUỖI_BẰNG_DẤU_GẠCH_NGANG(words_list))
            
            NẾU NOT KIỂM_TRA_BẮT_ĐẦU_BẰNG(normalized_code, "GRAB-") THÌ:
                normalized_code = "GRAB-" + normalized_code
            HẾT NẾU
            
            HIỂN_THỊ "Ma don hang sau khi duoc chuan hoa: " + normalized_code
            
        // CHỨC NĂNG 3: ẨN SỐ ĐIỆN THOẠI KHÁCH HÀNG
        SANG NẾU choice == 3 THÌ:
            HIỂN_THỊ "--- Chuc nang 3: An so dien thoai khach hang ---"
            NẾU global_sender_name RỖNG THÌ:
                HIỂN_THỊ "Canh bao: Vui long chay Chuc nang 1 de nhap khoi tao don hang truoc!"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            KHỞI_TẠO s_phone = CẮT_KHOẢNG_TRẮNG(global_sender_phone)
            KHỞI_TẠO r_phone = CẮT_KHOẢNG_TRẮNG(global_receiver_phone)
            
            // Bẫy 2: Chứa ký tự không phải chữ số
            NẾU (NOT CHỈ_CHỨA_SỐ(s_phone)) HOẶC (NOT CHỈ_CHỨA_SỐ(r_phone)) THÌ:
                HIỂN_THỊ "So dien thoai khong hop le"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            // Bẫy 3: Không đúng 10 ký tự
            NẾU ĐỘ_DÀI(s_phone) KHÁC 10 HOẶC ĐỘ_DÀI(r_phone) KHÁC 10 THÌ:
                HIỂN_THỊ "So dien thoai khong hop le: So dien thoai phai co dung 10 ky tu"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            KHỞI_TẠO hidden_sender = CẮT_CHUỖI(s_phone, từ 0 đến 3) + "*****" + CẮT_CHUỖI(s_phone, từ 8 đến 10)
            KHỞI_TẠO hidden_receiver = CẮT_CHUỖI(r_phone, từ 0 đến 3) + "*****" + CẮT_CHUỖI(r_phone, từ 8 đến 10)
            
            HIỂN_THỊ "SDT nguoi gui: " + hidden_sender
            HIỂN_THỊ "SDT nguoi nhan: " + hidden_receiver
            
        // CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ
        SANG NẾU choice == 4 THÌ:
            HIỂN_THỊ "--- Chuc nang 4: Tim kiem va thay the tu khoa ---"
            
            // Bẫy 4: Chưa có thông tin ghi chú giao hàng
            NẾU global_order_notes RỖNG THÌ:
                HIỂN_THỊ "Chua co ghi chu giao hang de tim kiem"
                TIẾP_TỤC VÒNG LẶP
            HẾT NẾU
            
            NHẬP search_term, replace_term TỪ BÀN PHÍM
            
            NẾU search_term TỒN TẠI TRONG global_order_notes THÌ:
                KHỞI_TẠO match_count = ĐẾM_SỐ_LẦN_XUẤT_HIỆN(global_order_notes, search_term)
                global_order_notes = THAY_THẾ_CHUỖI(global_order_notes, search_term, replace_term)
                
                HIỂN_THỊ "So len xuat hien cua tu khoa: " + match_count
                HIỂN_THỊ "Ghi chu don hang sau khi thay the: " + global_order_notes
            HOẶC LẠI:
                HIỂN_THỊ "Loi: Khong tim thay tu khoa can tim trong ghi chu giao hang"
            HẾT NẾU
            
        // CHỨC NĂNG 5: THOÁT
        SANG NẾU choice == 5 THÌ:
            HIỂN_THỊ "Thoat chuong trinh"
            THOÁT VÒNG LẶP (break)
        HẾT NẾU
    HẾT VÒNG LẶP

// Khởi chạy chương trình chính nếu là file thực thi độc lập
NẾU định_danh_hệ_thống == "__main__" THÌ:
    GỌI HÀM main()
HẾT NẾU
