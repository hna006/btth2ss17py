import functools
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]
def show_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    for p in product_list:
        try:
            code, name, price, rating = p.split("-")
            price_int = int(price)
            template = "Mã: {code:<10} | Tên: {name:<20} | Giá: {price:,} VND | Rating: {rating}*"
            data = {"code": code, "name": name, "price": price_int, "rating": rating}
            print(template.format_map(data))
        except (ValueError, IndexError):
            print(f"Bỏ qua sản phẩm {p.split('-')[0]} do sai cấu trúc dữ liệu")
def sort_products():
    try:
        product_list.sort(key=lambda p: (
            -float(p.split("-")[3]),
            int(p.split("-")[2])
        ))
        print("--- SẮP XẾP SẢN PHẨM ---")
        for i, p in enumerate(product_list, 1):
            print(f"{i}. {p}")
    except Exception:
        print("Có lỗi dữ liệu, không thể sắp xếp.")
def total_value():
    try:
        prices = [int(p.split("-")[2]) for p in product_list if p.split("-")[2].isdigit()]
        total = functools.reduce(lambda a, b: a + b, prices)
        print("--- TỔNG GIÁ TRỊ KHO ---")
        print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")
    except Exception:
        print("Có lỗi dữ liệu, không thể tính tổng.")
def main():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1": show_labels()
            case "2": sort_products()
            case "3": total_value()
            case "4":
                print("Kết thúc chương trình.")
                break
            case _: print("Lựa chọn không hợp lệ!")
main()
