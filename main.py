employee_count = int(
    input("Nhập số lượng nhân viên: ")
)

for i in range(employee_count):

    print(f"\nNhân viên {i + 1}")

    employee_name = input("Nhập tên nhân viên: ")

    work_days = int(
        input("Nhập số ngày làm việc: ")
    )

    if work_days < 0 or work_days > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if work_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")

    print("Biểu đồ ngày làm việc:")

    for row in range(1):
        for star in range(work_days):
            print("*", end=" ")
        print()

    if work_days >= 18:
        print("Làm việc chăm chỉ")

    elif work_days < 10:
        print("Làm việc ít")

    else:
        print("Làm việc bình thường")