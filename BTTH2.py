ten_shop = ""
ten_sanpham = ""
mota = ""
danhmuc = ""
danhsach = []
check = 0 
while check != 5 :
    print(f"+{'='*55}+")
    print(f"|{'HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPE':^55}|")
    print(f"+{'='*55}+")
    print(f"| {'1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê':<53}|")
    print(f"| {'2. Chuẩn hóa tên shop':<53}|")
    print(f"| {'3. Kiểm tra mã giảm giá hợp lệ':<53}|")
    print(f"| {'4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm':<53}|")
    print(f"| {'5. Thoát chương trình':<53}|")
    print(f"+{'='*55}+")
    check = input("-> Mời bạn chọn chức năng (1-5) : ")
    match check : 
        case "1" : 
            ten_shop_demo = ""
            while ten_shop_demo == "":
                ten_shop_demo = input("\nNhập tên shop : ").strip()
                if ten_shop_demo == "" :
                    print("\nTên shop không được để trống ! Vui lòng nhập lại \n")
            ten_shop = ten_shop_demo.strip()

            ten_san_pham_demo = ""
            while ten_san_pham_demo == "":
                ten_san_pham_demo = input("\nNhập tên sản phẩm shop : ").strip()
                if ten_san_pham_demo == "" :
                    print("\nTên sản phẩm shop không được để trống ! Vui lòng nhập lại \n")
            ten_sanpham = ten_san_pham_demo.strip()

            mota_demo = ""
            while mota_demo == "":
                mota_demo = input("\nNhập mô tả shop : ").strip()
                if mota_demo == "" :
                    print("\n Mô tả không được để trống ! Vui lòng nhập lại \n")
            mota = mota_demo.strip()

            danhmuc_demo = ""
            while danhmuc_demo == "":
                danhmuc_demo = input("\nNhập danh mục shop : ").strip()
                if danhmuc_demo == "" :
                    print("\n Danh mục không được để trống ! Vui lòng nhập lại \n")
            mota = danhmuc_demo.strip()

            danhsach_demo =  ""
            while danhsach_demo == "":
                danhsach_demo = input("\n Nhập danh mục sản phẩm : ")
                if danhsach_demo.strip() != "" : 
                    clean = danhsach_demo.replace(" ","")
                    danhsach = clean.strip()
                else :
                    print("\n Danh mục không được để trống , vui lòng nhập lai \n")
            print("\n === NHẬP DỮ LIỆU VÀ XEM THỐNG KÊ ===\n")
            print(f"\nTên shop sau khi loại bỏ khoảng trắng đầu và cuối : {ten_shop.strip()}\n")
            print(f"Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ : {ten_shop.strip().title()}\n")
            print(f"Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối : {mota.strip()}\n")
            print(f"Độ dài mô tả sản phẩm : {len(mota.strip())}\n")
            print(f"Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển hoá thành chữ thường : {danhmuc.strip().title()}\n")
            print(f"Danh sách từ khóa sau khi chuẩn hóa khoảng trắng : {danhsach}\n")
            print(f"Số lượng từ khóa tìm kiếm : {len(danhsach)}\n")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ thường : {mota.lower()}\n")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa : {mota.upper()}\n")
        case "2" :
            print(f"\nTên shop ban đầu : {ten_shop.strip()}")
            print(f"Tên shop sau khi được chuẩn hóa : ")
            print(f"Shop-{ten_shop.strip().replace(" ","-").lower()}\n")
        case "3" : 
            bug = ""
            check = True 
            ma = input("Nhập một mã giá : ")
            if ma.strip() == "":
                bug += "Mã giảm giá không được rỗng\n"
                check = False 
            if " " in ma :
                bug += "Mã giảm giá không được chứa khoảng trắng\n"
                check = False 
            if len(ma) < 8 or len(ma) > 12 :
                bug += "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự\n"
                check = False
            if ma != ma.upper() :
                bug += "Mã giảm giá phải được viết hoa toàn bộ\n"
                check = False 
            if not ma.isalnum() :
                bug += "Mã giảm giá chỉ được chứa chữ cái và chữ số\n"
                check = False 
            if ma[0:4] != "SALE" :
                bug += "Mã giảm giá phải bắt đầu bằng chuỗi SALE\n"
                check = False 
            if check == True : 
                danhsach.append(ma)
                print("Mã giảm giá hợp lệ")
            else : 
                print(bug)
                print("Vui lòng nhập lại : ")
        case "4" :
            tim = input("\nNhập từ khóa muốn tìm : ").strip()
            if danhsach.count(tim) == 0 : 
                print("Không tìm thấy từ khóa cần tìm")
            else : 
                thaythe = input("Nhập từ khóa muốn thay thế : ").strip()
                danhsach_new = danhsach.replace(tim,thaythe)
                print("\n Thay thế thành công ! \n")
                print(danhsach_new)
        case "5" : 
            print("\nKết thúc chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ , vui lòng nhập lại ")





