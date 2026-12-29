"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left
import re

LIMITS = [10, 100, 300]  # ngưỡng bậc theo đơn vị 0,1 km
RATES = {"4": [12000, 15800, 13600, 11000], "7": [13000, 17600, 15000, 12400]}
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}


def money(value):
    """Định dạng tiền đồng có dấu phân cách hàng nghìn."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Định dạng quãng đường lưu theo đơn vị 0,1 km."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Kiểm tra và chuẩn hóa loại xe 4 hoặc 7 chỗ."""
    car = str(text).strip()
    if car not in RATES:
        raise ValueError("Loại xe phải là 4 hoặc 7")
    return car


def parse_km(text):
    """Đọc quãng đường 0.1–999.9 km, tối đa một chữ số thập phân."""
    value = str(text).strip()
    message = "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
    if not re.fullmatch(r"\d+(?:\.\d)?", value):
        raise ValueError(message)
    whole, dot, decimal = value.partition(".")
    tenths = int(whole) * 10 + (int(decimal) if dot else 0)
    if not 1 <= tenths <= 9999:
        raise ValueError(message)
    return tenths


def tier_of(tenths):
    """Trả về chỉ số bậc (0–3); ngưỡng thuộc bậc dưới."""
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Tính cước lũy tiến, chỉ tính phần quãng đường thuộc từng bậc."""
    car = check_car(car)
    total = 0
    lower = 0
    for index, rate in enumerate(RATES[car]):
        upper = LIMITS[index] if index < len(LIMITS) else tenths
        segment = max(0, min(tenths, upper) - lower)
        total += segment * rate // 10
        lower = upper
        if tenths <= upper:
            break
    return total


def many_trips(car, text):
    """Tính danh sách chuyến; nếu có chuyến sai thì báo lỗi và không trả kết quả dở dang."""
    car = check_car(car)
    fields = [part.strip() for part in str(text).split(";") if part.strip()]
    if not fields:
        raise ValueError("Chưa nhập chuyến nào")
    rows = []
    for number, field in enumerate(fields, 1):
        try:
            tenths = parse_km(field)
        except ValueError as error:
            raise ValueError("Chuyến thứ %d: %s" % (number, error)) from None
        rows.append((tenths, tier_of(tenths), fare(car, tenths)))
    return rows
