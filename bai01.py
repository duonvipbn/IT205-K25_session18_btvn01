import sys


def display_orders(orders_list):
    if not orders_list:
        print("\n" + "=" * 50)
        print("[THÔNG BÁO]: Hiện tại chưa có đơn hàng nào trong hệ thống.")
        print("=" * 50)
        return

    print("\n" + "=" * 80)
    print(
        f"{'Mã ĐH':<10} | {'Tên Đại Lý':<25} | {'Giá Trị (VND)':<18} | {'Trạng Thái':<12}"
    )
    print("-" * 80)
    for order in orders_list:
        price_formatted = f"{order['price']:,}"
        print(
            f"{order['id']:<10} | {order['name']:<25} | {price_formatted:<18} | {order['status']:<12}"
        )
    print("=" * 80 + "\n")


def add_new_order(orders_list):
    print("\n--- TẠO MỚI ĐƠN HÀNG ĐẠI LÝ ---")

    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if not order_id:
            print("[Lỗi]: Mã đơn hàng không được để trống. Vui lòng nhập lại.")
            continue
        break

    for order in orders_list:
        if order["id"] == order_id:
            print(
                f"\n[ERR-01]: Trùng mã đơn hàng '{order_id}' đã tồn tại! Hủy thao tác."
            )
            return

    while True:
        agency_name = input("Nhập tên đại lý: ").strip()
        if not agency_name:
            print("[Lỗi]: Tên đại lý không được để trống. Vui lòng nhập lại.")
            continue
        break

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))
            if price <= 0:
                print(
                    "[Lỗi]: Giá trị đơn hàng phải lớn hơn 0. Vui lòng nhập lại."
                )
                continue
            break
        except ValueError:
            print(
                "[Lỗi]: Giá trị đơn hàng phải là một số nguyên hợp lệ. Vui lòng nhập lại."
            )

    new_order = {
        "id": order_id,
        "name": agency_name,
        "price": price,
        "status": "Unpaid",
    }
    orders_list.append(new_order)
    print(
        f"\n[THÀNH CÔNG]: Đơn hàng '{order_id}' đã được thêm mới thành công!"
    )


def update_order_status(orders_list):
    print("\n--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()

    for order in orders_list:
        if order["id"] == order_id:
            if order["status"] == "Unpaid":
                order["status"] = "Paid"
                print(
                    f"\n[THÀNH CÔNG]: Đơn hàng '{order_id}' đã chuyển sang trạng thái [Paid]."
                )
                return
            elif order["status"] == "Paid":
                print(
                    f"\n[ERR-04]: Đơn hàng '{order_id}' đã được thanh toán [Paid] từ trước!"
                )
                return

    print(
        f"\n[ERR-03]: Không tìm thấy mã đơn hàng '{order_id}' trong hệ thống."
    )


def calculate_revenue_and_discount(orders_list):
    total_revenue = 0

    for order in orders_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    if total_revenue >= 100000000:
        discount_percentage = 5
    else:
        discount_percentage = 0

    discount_amount = int(total_revenue * (discount_percentage / 100))

    return total_revenue, discount_percentage, discount_amount


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid",
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid",
        },
    ]

    while True:
        print("\n" + "=" * 45)
        print("   HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ")
        print("=" * 45)
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("=" * 45)

        try:
            choice = int(input("Nhập lựa chọn của bạn (1-5): "))
        except ValueError:
            print(
                "\n[Lỗi]: Vui lòng chỉ nhập số nguyên từ 1 đến 5. Thử lại!"
            )
            continue

        if choice == 1:
            display_orders(orders)
        elif choice == 2:
            add_new_order(orders)
        elif choice == 3:
            update_order_status(orders)
        elif choice == 4:
            total_rev, disc_percent, disc_amt = calculate_revenue_and_discount(
                orders
            )

            print("\n" + "-" * 50)
            print(" BÁO CÁO DOANH THU & CHIẾT KHẤU")
            print("-" * 50)
            print(f" Tổng doanh thu thực tế (Paid) : {total_rev:,} VND")
            print(f" Tỷ lệ chiết khấu áp dụng     : {disc_percent}%")
            print(f" Tiền chiết khấu nhận được     : {disc_amt:,} VND")
            print("-" * 50)
        elif choice == 5:
            print("\nCảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            sys.exit()
        else:
            print("\n[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1-5.")


if __name__ == "__main__":
    main()
