# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input / Output
# Input
# Lựa chọn menu (int)
# 1: Xem giỏ hàng
# 2: Thêm sản phẩm
# 3: Cập nhật số lượng
# 4: Xóa sản phẩm
# 5: Thoát
# Mã sản phẩm (str)
# Tên sản phẩm (str)
# Số lượng (int)
# Đơn giá (int)
# Output
# Danh sách sản phẩm trong giỏ hàng.
# Tổng số lượng sản phẩm.
# Tổng tiền thanh toán.
# Thông báo thêm sản phẩm thành công.
# Thông báo cập nhật thành công.
# Thông báo xóa thành công.
# Thông báo lỗi khi dữ liệu không hợp lệ.
# Thông báo thoát chương trình.

# Các hàm/phương thức sử dụng
# append() : thêm sản phẩm mới
# pop() : xóa sản phẩm
# len() : đếm số phần tử
# range() : duyệt danh sách
# sum() : tính tổng
# upper() : chuẩn hóa mã sản phẩm
# strip() : xóa khoảng trắng
# Kiểm tra dữ liệu
# Menu phải từ 1 → 5
# Số lượng > 0
# Đơn giá > 0
# Mã sản phẩm phải tồn tại khi cập nhật hoặc xóa

# Khởi tạo cart_items

# Lặp vô hạn

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn = 1
#         Hiển thị giỏ hàng
#         Tính tổng số lượng
#         Tính tổng tiền

#     Nếu lựa chọn = 2
#         Nhập thông tin sản phẩm

#         Nếu mã tồn tại
#             Cộng dồn số lượng
#         Ngược lại
#             Thêm sản phẩm mới

#     Nếu lựa chọn = 3
#         Nhập mã sản phẩm
#         Tìm kiếm

#         Nếu tìm thấy
#             Cập nhật số lượng
#         Ngược lại
#             Báo lỗi

#     Nếu lựa chọn = 4
#         Nhập mã sản phẩm

#         Nếu tìm thấy
#             Xóa sản phẩm
#         Ngược lại
#             Báo lỗi

#     Nếu lựa chọn = 5
#         Thoát chương trình

#     Ngược lại
#         Báo lỗi menu

cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]


while True:

    print("\n" + "=" * 60)
    print("SHOPEE CART MANAGEMENT SYSTEM".center(60))
    print("=" * 60)

    print("[1] Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("[2] Thêm sản phẩm mới / Cộng dồn số lượng")
    print("[3] Cập nhật số lượng của một sản phẩm")
    print("[4] Xóa sản phẩm khỏi giỏ hàng")
    print("[5] Thoát chương trình")

    choice = input("\nMời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    match choice:

        # ==================================================
        case 1:

            if len(cart_items) == 0:
                print("Giỏ hàng đang trống!")
                continue

            print("\n--- CHI TIẾT GIỎ HÀNG ---")

            print(
                f"{'STT':<5}"
                f"{'Mã SP':<10}"
                f"{'Tên Sản Phẩm':<30}"
                f"{'SL':<8}"
                f"{'Đơn Giá':<15}"
                f"{'Thành Tiền':<15}"
            )

            total_quantity = 0
            total_amount = 0

            for index, item in enumerate(cart_items, start=1):

                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                unit_price = item[3]

                amount = quantity * unit_price

                total_quantity += quantity
                total_amount += amount

                print(
                    f"{index:<5}"
                    f"{product_id:<10}"
                    f"{product_name:<30}"
                    f"{quantity:<8}"
                    f"{unit_price:<15,}"
                    f"{amount:<15,}"
                )

            print("-" * 90)
            print(f"Tổng số lượng sản phẩm: {total_quantity}")
            print(f"TỔNG TIỀN THANH TOÁN: {total_amount:,} VNĐ")

        # ==================================================
        case 2:

            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            product_name = input("Nhập tên sản phẩm: ").strip()

            try:
                quantity = int(input("Nhập số lượng: "))
                unit_price = int(input("Nhập đơn giá: "))
            except ValueError:
                print("Số lượng hoặc đơn giá không hợp lệ!")
                continue

            if quantity <= 0 or unit_price <= 0:
                print("Số lượng và đơn giá phải lớn hơn 0!")
                continue

            found = False

            for item in cart_items:

                if item[0] == product_id:

                    item[2] += quantity
                    found = True

                    print("Sản phẩm đã tồn tại, cộng dồn số lượng thành công!")
                    break

            if not found:

                cart_items.append(
                    [product_id, product_name, quantity, unit_price]
                )

                print("Thêm sản phẩm mới thành công!")

        # ==================================================
        case 3:

            product_id = input(
                "Nhập mã sản phẩm cần cập nhật: "
            ).strip().upper()

            found = False

            for item in cart_items:

                if item[0] == product_id:

                    try:
                        new_quantity = int(
                            input("Nhập số lượng mới: ")
                        )
                    except ValueError:
                        print("Số lượng không hợp lệ!")
                        found = True
                        break

                    if new_quantity <= 0:
                        print("Số lượng phải lớn hơn 0!")
                        found = True
                        break

                    item[2] = new_quantity

                    print("Cập nhật thành công!")
                    found = True
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        # ==================================================
        case 4:

            product_id = input(
                "Nhập mã sản phẩm cần xóa: "
            ).strip().upper()

            found = False

            for i in range(len(cart_items)):

                if cart_items[i][0] == product_id:

                    removed_item = cart_items.pop(i)

                    print(
                        f"Đã xóa sản phẩm: {removed_item[1]}"
                    )

                    found = True
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        # ==================================================
        case 5:

            print("Tạm biệt!")
            break

        # ==================================================
        case _:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 5!"
            )