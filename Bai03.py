global_sender_name = ""
global_sender_phone = ""
global_pickup_address = ""
global_receiver_name = ""
global_receiver_phone = ""
global_delivery_address = ""
global_order_code = ""
global_order_notes = ""

def main():
    global global_sender_name
    global global_sender_phone
    global global_pickup_address
    global global_receiver_name
    global global_receiver_phone
    global global_delivery_address
    global global_order_code
    global global_order_notes

    while True:
        print("\n" + "="*45)
        print("|     HE THONG QUAN LY DON HANG GRABEXPRESS |")
        print("="*45)
        print("| 1. Nhap va phan tich thong tin don hang   |")
        print("| 2. Chuan hoa ma don hang                  |")
        print("| 3. An so dien thoai khach hang            |")
        print("| 4. Tim kiem va thay the tu khoa ghi chu   |")
        print("| 5. Thoat chuong trinh                     |")
        print("="*45)
        
        user_choice = input("> Moi ban chon chuc nang (1-5): ").strip()
        
        if not user_choice.isdigit():
            print("Loi: Lua chon khong hop le va yeu cau nhap lai.")
            continue
            
        choice = int(user_choice)
        if choice < 1 or choice > 5:
            print("Loi: Lua chon khong hop le va yeu cau nhap lai.")
            continue
            
        if choice == 1:
            print("\n--- Chuc nang 1: Nhap du lieu don hang va xem bao cao thong ke ---")
            input_s_name = input("Nhap ten nguoi gui: ")
            input_s_phone = input("Nhap so dien thoai nguoi gui: ")
            input_pickup = input("Nhap dia chi lay hang: ")
            input_r_name = input("Nhap ten nguoi nhan: ")
            input_r_phone = input("Nhap so dien thoai nguoi nhan: ")
            input_delivery = input("Nhap dia chi giao hang: ")
            input_notes = input("Nhap ghi chu giao hang: ")
            
            if not input_s_name or input_s_name.isspace():
                print("Ten nguoi gui khong duoc bo trong")
                continue
            if not input_s_phone or input_s_phone.isspace():
                print("So dien thoai nguoi gui khong duoc bo trong")
                continue
            if not input_pickup or input_pickup.isspace():
                print("Dia chi lay hang khong duoc bo trong")
                continue
            if not input_r_name or input_r_name.isspace():
                print("Ten nguoi nhan khong duoc bo trong")
                continue
            if not input_r_phone or input_r_phone.isspace():
                print("So dien thoai nguoi nhan khong duoc bo trong")
                continue
            if not input_delivery or input_delivery.isspace():
                print("Dia chi giao hang khong duoc bo trong")
                continue
            if not input_notes or input_notes.isspace():
                print("Ghi chu giao hang khong duoc bo trong")
                continue
                
            global_sender_name = input_s_name
            global_sender_phone = input_s_phone
            global_pickup_address = input_pickup
            global_receiver_name = input_r_name
            global_receiver_phone = input_r_phone
            global_delivery_address = input_delivery
            global_order_notes = input_notes
            
            print("\nBAO CAO THONG KE CHI TIET DON HANG:")
            print(f"+ Ten nguoi gui sau khi chuan hoa: '{global_sender_name.strip().title()}'")
            print(f"+ Ten nguoi nhan sau khi chuan hoa: '{global_receiver_name.strip().title()}'")
            
            clean_pickup = " ".join(global_pickup_address.split())
            print(f"+ Dia chi lay hang sau khi chuan hoa khoang trang: '{clean_pickup}'")
            
            clean_delivery = " ".join(global_delivery_address.split())
            print(f"+ Dia chi giao hang sau khi chuan hoa khoang trang: '{clean_delivery}'")
            
            print(f"+ Ghi chu giao hang sau khi loai bo khoang trang dau va cuoi: '{global_order_notes.strip()}'")
            print(f"+ Do dai ghi chu giao hang: {len(global_order_notes)} ky tu")
            
            word_count = len(global_order_notes.split())
            print(f"+ So luong tu trong ghi chu giao hang: {word_count} tu")
            print(f"+ Ghi chu giao hang dang chu thuong: '{global_order_notes.lower()}'")
            print(f"+ Ghi chu giao hang dang chu hoa: '{global_order_notes.upper()}'")

        elif choice == 2:
            print("\n--- Chuc nang 2: Chuan hoa ma don hang ---")
            if not global_sender_name:
                print("Canh bao: Vui long chay Chuc nang 1 de nhap khoi tao don hang truoc!")
                continue
                
            input_code = input("Nhap ma don hang: ")
            if not input_code or input_code.isspace():
                print("Ma don hang khong duoc bo trong")
                continue
                
            global_order_code = input_code
            print(f"Ma don hang ban dau: \"{global_order_code}\"")
            
            words = global_order_code.strip().split()
            normalized_code = "-".join(words).upper()
            
            if not normalized_code.startswith("GRAB-"):
                normalized_code = "GRAB-" + normalized_code
                
            print(f"Ma don hang sau khi duoc chuan hoa: \"{normalized_code}\"")

        elif choice == 3:
            print("\n--- Chuc nang 3: An so dien thoai khach hang ---")
            if not global_sender_name:
                print("Canh bao: Vui long chay Chuc nang 1 de nhap khoi tao don hang truoc!")
                continue
                
            s_phone_clean = global_sender_phone.strip()
            r_phone_clean = global_receiver_phone.strip()
            
            valid_s = True
            valid_r = True
            
            if not s_phone_clean.isdigit() or not r_phone_clean.isdigit():
                print("So dien thoai khong hop le")
                continue
                
            if len(s_phone_clean) != 10 or len(r_phone_clean) != 10:
                print("So dien thoai khong hop le: So dien thoai phai co dung 10 ky tu")
                continue
                
            hidden_sender = s_phone_clean[:3] + "*****" + s_phone_clean[-2:]
            hidden_receiver = r_phone_clean[:3] + "*****" + r_phone_clean[-2:]
            
            print(f"SDT nguoi gui: {hidden_sender}")
            print(f"SDT nguoi nhan: {hidden_receiver}")

        elif choice == 4:
            print("\n--- Chuc nang 4: Tim kiem va thay the tu khoa ---")
            if not global_order_notes:
                print("Chua co ghi chu giao hang de tim kiem")
                continue
                
            search_term = input("Tu khoa can tim: ")
            replace_term = input("Tu khoa thay thế: ")
            
            if search_term in global_order_notes:
                match_count = global_order_notes.count(search_term)
                updated_notes = global_order_notes.replace(search_term, replace_term)
                global_order_notes = updated_notes
                
                print(f"So len xuat hien cua tu khoa: {match_count}")
                print(f"Ghi chu don hang sau khi thay the:\n{global_order_notes}")
            else:
                print("Loi: Khong tim thay tu khoa can tim trong ghi chu giao hang")

        elif choice == 5:
            print("Thoat chuong trinh")
            break

if __name__ == "__main__":
    main()