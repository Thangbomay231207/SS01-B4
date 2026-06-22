shop_name = ""
product_name = ""
description = ""
category = ""
keywords_str = ""
coupon_list = []

while True:
    print("+===================================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE    |")
    print("+===================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê  |")
    print("| 2. Chuẩn hóa tên shop                             |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                    |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả sp    |")
    print("| 5. Thoát chương trình                             |")
    print("+===================================================+")
    choice_input = input("> Mời bạn chọn chức năng (1-5): ")

    match choice_input:
        case "1":
            while True:
                shop_name = input("Nhập tên shop: ")
                if not shop_name.strip():
                    print("Tên shop không được bỏ trống")
                else:
                    break

            product_name = input("Nhập tên sản phẩm: ")

            while True:
                description = input("Nhập mô tả sản phẩm: ")
                if not description.strip():
                    print("Mô tả sản phẩm không được rỗng")
                else:
                    break

            category = input("Nhập danh mục sản phẩm: ")
            keywords_str = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

            print("\n--- BÁO CÁO THỐNG KÊ ---")
            print(f"Tên shop: {shop_name.strip()}")

            p_name_trim = product_name.strip()
            title_case_name = " ".join([w.capitalize() for w in p_name_trim.split()]) if p_name_trim else ""
            print(f"Tên sản phẩm: {title_case_name}")

            desc_trim = description.strip()
            print(f"Mô tả sản phẩm: {desc_trim}")
            print(f"Độ dài mô tả sản phẩm: {len(desc_trim)}")

            cat_clean = " ".join(category.strip().split()).lower()
            print(f"Danh mục sản phẩm: {cat_clean}")

            keyword_count = 0
            kw_list_str = ""
            if keywords_str.strip():
                tokens = [t.strip() for t in keywords_str.split(",")]
                keyword_count = len(tokens)
                kw_list_str = ", ".join(tokens)
            print(f"Danh sách từ khóa: {kw_list_str}")
            print(f"Số lượng từ khóa tìm kiếm: {keyword_count}")
            print(f"Mô tả sản phẩm (chữ thường): {desc_trim.lower()}")
            print(f"Mô tả sản phẩm (chữ hoa): {desc_trim.upper()}")

        case "2":
            if not shop_name.strip():
                print("Vui lòng thực hiện chức năng 1 để nhập tên shop trước.")
            else:
                print(f"Tên shop ban đầu: {shop_name}")
                normalized_shop = "-".join(shop_name.strip().lower().split())
                if not normalized_shop.startswith("shop-"):
                    normalized_shop = "shop-" + normalized_shop
                print(f"Tên shop sau khi được chuẩn hóa: {normalized_shop}")

        case "3":
            coupon = input("Nhập mã giảm giá: ")

            if not coupon:
                print("Lỗi: Mã giảm giá không được rỗng")
            elif " " in coupon:
                print("Lỗi: Mã giảm giá không được chứa khoảng trắng")
            elif not (6 <= len(coupon) <= 12):
                print("Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")
            elif not coupon.isupper():
                print("Lỗi: Mã giảm giá phải được viết hoa toàn bộ")
            elif not coupon.isalnum():
                print("Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif not coupon.startswith("SALE"):
                print("Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE")
            else:
                print("Mã giảm giá hợp lệ")
                coupon_list.append(coupon)
                print(f"Danh sách mã giảm giá hiện tại: {coupon_list}")

        case "4":
            if not description.strip():
                print("Vui lòng thực hiện chức năng 1 để nhập mô tả sản phẩm trước.")
            else:
                find_key = input("Từ khóa cần tìm: ")
                replace_key = input("Từ khóa thay thế: ")

                if find_key not in description:
                    print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm.")
                else:
                    count = description.count(find_key)
                    updated_desc = description.replace(find_key, replace_key)
                    print(f"Số lần xuất hiện của từ khóa: {count}")
                    print(f"Mô tả sau khi thay thế:\n{updated_desc}")
                    description = updated_desc

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại.")

    print()