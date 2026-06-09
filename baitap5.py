er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def find_patient_index(patients, er_id):
    """
    Tìm vị trí bệnh nhân theo mã ER.

    Parameters:
        patients (list): Danh sách bệnh nhân.
        er_id (str): Mã ER cần tìm.

    Returns:
        int: Index nếu tìm thấy, ngược lại trả về -1.
    """
    er_id = er_id.strip().upper()

    for index, patient in enumerate(patients):
        if patient.startswith(er_id):
            return index

    return -1


def extract_vital_value(vital_string):
    """
    Tách giá trị số từ chuỗi sinh hiệu.

    Parameters:
        vital_string (str): Ví dụ HR:115 hoặc TEMP:39.5

    Returns:
        float
    """
    return float(vital_string.split(":")[1])


def is_positive_number(value):
    """
    Kiểm tra chuỗi có phải số dương hay không.

    Parameters:
        value (str)

    Returns:
        bool
    """
    value = value.replace(".", "", 1)

    return value.isdigit()


def display_dashboard(patients):
    """
    Hiển thị bảng theo dõi bệnh nhân.
    """
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("\n--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")

    for i, patient in enumerate(patients, start=1):
        er_id, name, hr, temp = patient.split("|")

        print(
            f"{i}. [{er_id}] {name} | "
            f"Nhịp tim: {extract_vital_value(hr):.0f} bpm | "
            f"Nhiệt độ: {extract_vital_value(temp):.1f} °C"
        )

    print("-----------------------------------------------------------------")


def admit_patient(patients):
    """
    Tiếp nhận bệnh nhân mới.
    """
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()

    if er_id == "":
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patients, er_id) != -1:
        print("\nMã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if name == "":
        print("\nTên bệnh nhân không được để trống!")
        return

    while True:
        hr = input("Nhập nhịp tim HR: ").strip()

        if is_positive_number(hr) and float(hr) > 0:
            break

        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")

    while True:
        temp = input("Nhập nhiệt độ TEMP: ").strip()

        if is_positive_number(temp) and float(temp) >= 36.5:
            break

        print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")

    record = f"{er_id}|{name}|HR:{hr}|TEMP:{temp}"

    patients.append(record)

    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print(record)


def update_vitals(patients):
    """
    Cập nhật sinh hiệu bệnh nhân.
    """
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    data = patients[index].split("|")

    print(f"Tìm thấy bệnh nhân: {data[1]}")
    print(f"Sinh hiệu hiện tại: {data[2]} | {data[3]}")

    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":

        value = input("Nhập nhịp tim mới: ").strip()

        if not (is_positive_number(value) and float(value) > 0):
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            return

        data[2] = f"HR:{value}"

        patients[index] = "|".join(data)

        print("\nCập nhật nhịp tim thành công!")

    elif choice == "2":

        value = input("Nhập nhiệt độ mới: ").strip()

        if not (is_positive_number(value) and float(value) >= 36.5):
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            return

        data[3] = f"TEMP:{value}"

        patients[index] = "|".join(data)

        print("\nCập nhật nhiệt độ thành công!")

    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    """
    Lọc bệnh nhân nguy kịch.
    """
    if not patients:
        print("Khoa cấp cứu hiện đang trống.")
        return

    critical = []

    for patient in patients:
        er_id, name, hr, temp = patient.split("|")

        hr_value = extract_vital_value(hr)
        temp_value = extract_vital_value(temp)

        if hr_value > 100 or temp_value >= 39:
            critical.append(patient)

    if len(critical) == 0:
        print("\n--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for i, patient in enumerate(critical, start=1):
        er_id, name, hr, temp = patient.split("|")

        print(
            f"{i}. [{er_id}] {name} | "
            f"HR: {extract_vital_value(hr):.0f} bpm | "
            f"TEMP: {extract_vital_value(temp):.1f} °C | "
            f"CẦN XỬ LÝ KHẨN CẤP"
        )

    print("-----------------------------------------------------")
    print(f"Tổng số ca nguy kịch: {len(critical)}")


def discharge_patient(patients):
    """
    Xuất viện hoặc chuyển khoa.
    """
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input(
        "Nhập mã ER cần xóa khỏi hệ thống: "
    ).strip().upper()

    if er_id == "":
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient_name = patients[index].split("|")[1]

    patients.pop(index)

    print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")


def display_menu():
    """
    Hiển thị menu hệ thống.
    """
    print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
    print("1. Bảng theo dõi bệnh nhân")
    print("2. Tiếp nhận ca cấp cứu mới")
    print("3. Cập nhật lại sinh hiệu")
    print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
    print("5. Xuất viện / Chuyển khoa")
    print("6. Thoát chương trình")
    print("=================================================")


def main():
    """
    Hàm điều khiển chương trình chính.
    """
    while True:
        display_menu()

        try:
            choice = int(input("Chọn chức năng (1-6): ").strip())

            match choice:
                case 1:
                    display_dashboard(er_patients)

                case 2:
                    admit_patient(er_patients)

                case 3:
                    update_vitals(er_patients)

                case 4:
                    trigger_red_alert(er_patients)

                case 5:
                    discharge_patient(er_patients)

                case 6:
                    print("Kết thúc ca trực. Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ!")

        except ValueError:
            print("Lựa chọn không hợp lệ!")


main()