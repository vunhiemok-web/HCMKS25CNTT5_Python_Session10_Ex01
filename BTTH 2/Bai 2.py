playlist = []

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
    print("1. Thêm bài hát vào danh sách phát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và Trích xuất danh sách")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
        continue

    choice = int(choice)

    match choice:

        # ==========================================
        case 1:

            print("\n----- THÊM BÀI HÁT -----")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí bất kỳ")

            add_choice = input("Nhập lựa chọn: ")

            if not add_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                continue

            add_choice = int(add_choice)

            song_name = input("Nhập tên bài hát: ").strip()

            if add_choice == 1:

                playlist.append(song_name)

                print("Thêm bài hát thành công!")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")

            elif add_choice == 2:

                position = input("Nhập vị trí muốn chèn: ")

                if not position.isdigit():
                    print("Vị trí không hợp lệ.")
                    continue

                position = int(position)

                if position < 1 or position > len(playlist) + 1:
                    print("Vị trí không hợp lệ.")
                    continue

                playlist.insert(position - 1, song_name)

                print("Chèn bài hát thành công!")
                print(f"Số lượng bài hát hiện tại: {len(playlist)}")

            else:
                print("Lựa chọn không hợp lệ!")

        # ==========================================
        case 2:

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue

            print("\n===== DANH SÁCH PHÁT =====")

            for index, song in enumerate(playlist, start=1):
                print(f"{index}. {song}")

        # ==========================================
        case 3:

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue

            print("\n----- XÓA BÀI HÁT -----")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")

            delete_choice = input("Nhập lựa chọn: ")

            if not delete_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                continue

            delete_choice = int(delete_choice)

            if delete_choice == 1:

                song_name = input("Nhập tên bài hát cần xóa: ")

                if song_name in playlist:

                    playlist.remove(song_name)

                    print(
                        f"Đã xóa bài hát '{song_name}' khỏi danh sách."
                    )

                else:
                    print(
                        "Không tìm thấy bài hát trong danh sách phát."
                    )

            elif delete_choice == 2:

                position = input("Nhập số thứ tự bài hát cần xóa: ")

                if not position.isdigit():
                    print("Vị trí không hợp lệ.")
                    continue

                position = int(position)

                if position < 1 or position > len(playlist):
                    print("Vị trí không hợp lệ.")
                    continue

                removed_song = playlist.pop(position - 1)

                print(
                    f"Đã xóa bài hát '{removed_song}' khỏi danh sách."
                )

            else:
                print("Lựa chọn không hợp lệ!")

        # ==========================================
        case 4:

            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue

            print("\n----- SẮP XẾP & TRÍCH XUẤT -----")
            print("1. Sắp xếp A -> Z")
            print("2. Sắp xếp Z -> A")
            print("3. Lấy 3 bài hát đầu tiên")

            sort_choice = input("Nhập lựa chọn: ")

            if not sort_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                continue

            sort_choice = int(sort_choice)

            if sort_choice == 1:

                playlist.sort()

                print("Danh sách sau khi sắp xếp A -> Z:")

                for song in playlist:
                    print(song)

            elif sort_choice == 2:

                playlist.sort(reverse=True)

                print("Danh sách sau khi sắp xếp Z -> A:")

                for song in playlist:
                    print(song)

            elif sort_choice == 3:

                first_three = playlist[:3]

                print("3 bài hát đầu tiên:")

                for song in first_three:
                    print(song)

            else:
                print("Lựa chọn không hợp lệ!")

        # ==========================================
        case 5:

            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        # ==========================================
        case _:

            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số nguyên!"
            )
            
# =========================================
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# =========================================

# 1. PHÂN TÍCH INPUT / OUTPUT

# a. Dữ liệu đầu vào

# - Lựa chọn menu chính (int)
#     + 1: Thêm bài hát vào danh sách phát
#     + 2: Xem danh sách phát
#     + 3: Xóa bài hát khỏi danh sách
#     + 4: Sắp xếp và trích xuất danh sách
#     + 5: Thoát chương trình

# - Lựa chọn menu phụ (int)

# - Tên bài hát (String)

# - Vị trí cần chèn hoặc xóa (int)

# -------------------------------------------------

# b. Dữ liệu đầu ra

# - Danh sách các bài hát hiện có trong playlist.

# - Thông báo thêm bài hát thành công.

# - Thông báo xóa bài hát thành công.

# - Danh sách sau khi sắp xếp A → Z.

# - Danh sách sau khi sắp xếp Z → A.

# - Danh sách 3 bài hát đầu tiên.

# - Thông báo lỗi khi người dùng nhập dữ liệu không hợp lệ.

# - Thông báo khi danh sách phát đang trống.

# - Thông báo khi thoát chương trình.

# =========================================
# 2. ĐỀ XUẤT GIẢI PHÁP
# =========================================

# a. Cấu trúc dữ liệu

# Sử dụng List để lưu danh sách bài hát.

# Ví dụ:

# playlist = []

# Mỗi phần tử trong List là tên của một bài hát (String).

# -------------------------------------------------

# b. Các phương thức và hàm sử dụng

# 1. append()

# Thêm bài hát vào cuối danh sách.

# Ví dụ:

# playlist.append(song_name)

# -------------------------------------------------

# 2. insert()

# Chèn bài hát vào vị trí bất kỳ.

# Ví dụ:

# playlist.insert(index, song_name)

# -------------------------------------------------

# 3. remove()

# Xóa bài hát theo tên.

# Ví dụ:

# playlist.remove(song_name)

# -------------------------------------------------

# 4. pop()

# Xóa bài hát theo vị trí.

# Ví dụ:

# playlist.pop(index)

# -------------------------------------------------

# 5. sort()

# Sắp xếp danh sách theo thứ tự bảng chữ cái.

# Ví dụ:

# playlist.sort()

# playlist.sort(reverse=True)

# -------------------------------------------------

# 6. len()

# Lấy số lượng bài hát hiện có trong danh sách.

# Ví dụ:

# len(playlist)

# -------------------------------------------------

# 7. Slicing

# Lấy 3 bài hát đầu tiên trong danh sách.

# Ví dụ:

# playlist[:3]

# -------------------------------------------------

# 8. while

# Dùng để tạo menu lặp liên tục cho đến khi người dùng chọn thoát.

# -------------------------------------------------

# 9. enumerate()

# Hiển thị danh sách bài hát kèm số thứ tự.

# Ví dụ:

# for index, song in enumerate(playlist, start=1)

# -------------------------------------------------

# 10. Kiểm tra dữ liệu hợp lệ

# - Dùng isdigit() để kiểm tra lựa chọn menu.

# - Kiểm tra danh sách rỗng bằng:

# if len(playlist) == 0

# - Kiểm tra vị trí hợp lệ:

# 1 <= position <= len(playlist)

# =========================================
# 3. THIẾT KẾ THUẬT TOÁN (PSEUDOCODE)
# =========================================

# Khởi tạo:

# playlist = []

# Lặp vô hạn:

#     Hiển thị menu chính

#     Nhập lựa chọn

#     Nếu dữ liệu không phải số:
#         Thông báo lỗi
#         Quay lại menu

#     Nếu lựa chọn = 1:

#         Hiển thị menu thêm bài hát

#         Nếu chọn thêm cuối danh sách:
#             Nhập tên bài hát
#             append()

#         Nếu chọn chèn theo vị trí:
#             Nhập tên bài hát
#             Nhập vị trí

#             Kiểm tra vị trí hợp lệ

#             insert()

#         Hiển thị số lượng bài hát hiện có

# -------------------------------------------------

#     Nếu lựa chọn = 2:

#         Nếu playlist rỗng:
#             Thông báo danh sách trống

#         Ngược lại:
#             Duyệt danh sách
#             Hiển thị từng bài hát kèm số thứ tự

# -------------------------------------------------

#     Nếu lựa chọn = 3:

#         Nếu playlist rỗng:
#             Thông báo danh sách trống

#         Ngược lại:

#             Hiển thị menu xóa

#             Nếu xóa theo tên:
#                 Nhập tên bài hát

#                 Nếu tồn tại:
#                     remove()

#                 Ngược lại:
#                     Thông báo không tìm thấy

#             Nếu xóa theo vị trí:
#                 Nhập vị trí

#                 Kiểm tra vị trí hợp lệ

#                 pop()

# -------------------------------------------------

#     Nếu lựa chọn = 4:

#         Nếu playlist rỗng:
#             Thông báo danh sách trống

#         Ngược lại:

#             Hiển thị menu sắp xếp

#             Nếu chọn 1:
#                 sort()
#                 Hiển thị danh sách A → Z

#             Nếu chọn 2:
#                 sort(reverse=True)
#                 Hiển thị danh sách Z → A

#             Nếu chọn 3:
#                 Lấy playlist[:3]
#                 Hiển thị 3 bài hát đầu tiên

# -------------------------------------------------

#     Nếu lựa chọn = 5:

#         Hiển thị:
#         "Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!"

#         Kết thúc chương trình

# -------------------------------------------------

#     Ngược lại:

#         Thông báo:
#         "Lựa chọn không hợp lệ, vui lòng nhập số nguyên."