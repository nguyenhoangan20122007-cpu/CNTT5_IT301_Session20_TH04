"""Chương trình menu dòng lệnh tính cước taxi Vinasun. Chạy: python main.py"""
from cuoc_taxi import LIMITS, RATES, NAMES, money, show_km, check_car, parse_km, tier_of, fare, many_trips


def show_menu(car):
    """In menu chính kèm loại xe đang chọn."""
    print()
    print("===== VINASUN - TÍNH CƯỚC (%s) =====" % NAMES[car].upper())
    print("1. Xem bảng cước")
    print("2. Chọn loại xe")
    print("3. Tính cước một chuyến")
    print("4. Tính cước nhiều chuyến")
    print("5. Thoát")


def show_table(car):
    """In bảng cước của loại xe car."""
    lows = [0] + LIMITS
    for k, rate in enumerate(RATES[car]):
        to = "đến " + show_km(LIMITS[k]) if k < len(LIMITS) else "trên " + show_km(lows[k])
        print("Bậc %d (%s): %s/km" % (k + 1, to, money(rate)))


def main():
    """Vòng lặp menu; bắt đầu với xe 4 chỗ; lỗi dữ liệu in thông báo."""
    car = "4"
    while True:
        show_menu(car)
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            print("Tạm biệt!")
            break
        if choice == "1":
            show_table(car)
        elif choice == "2":
            try:
                selected = check_car(input("Loại xe (4/7): "))
                car = selected
                print("Đang tính cho %s" % NAMES[car])
            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print("Tạm biệt!")
                break
        elif choice == "3":
            try:
                distance = parse_km(input("Quãng đường (km): "))
                print("%s | bậc %d | %s" % (show_km(distance), tier_of(distance) + 1, money(fare(car, distance))))
            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print("Tạm biệt!")
                break
        elif choice == "4":
            try:
                rows = many_trips(car, input("Nhập các quãng đường, cách nhau bằng dấu chấm phẩy: "))
                total = 0
                for distance, tier, amount in rows:
                    print("%s | bậc %d | %s" % (show_km(distance), tier + 1, money(amount)))
                    total += amount
                print("Tổng %d chuyến: %s" % (len(rows), money(total)))
            except ValueError as error:
                print("Lỗi: " + str(error))
            except EOFError:
                print("Tạm biệt!")
                break
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
