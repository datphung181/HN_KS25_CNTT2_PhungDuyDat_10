from tabulate import tabulate


class Patient:
    def __init__(self,patient_id,name,age,disease_name,examination_fee,medicine_fee,test_fee,insurance_discount):
        self.id = patient_id
        self.name = name
        self.age = age
        self.disease_name = disease_name
        self.examination_fee = examination_fee
        self.medicine_fee = medicine_fee
        self.test_fee = test_fee
        self.insurance_discount = insurance_discount
        self.total_hospital_fee = 0
        self.fee_type = ""

        self.calculate_hospital_fee()
        self.classify_fee()

    def calculate_hospital_fee(self):
        self.total_hospital_fee = (
            self.examination_fee
            + self.medicine_fee
            + self.test_fee
            - self.insurance_discount
        )

        if self.total_hospital_fee < 0:
            self.total_hospital_fee = 0

    def classify_fee(self):
        fee = self.total_hospital_fee

        if fee >= 5_000_000:
            self.fee_type = "Rất cao"
        elif fee >= 2_000_000:
            self.fee_type = "Cao"
        elif fee >= 500_000:
            self.fee_type = "Trung bình"
        else:
            self.fee_type = "Thấp"


class PatientManager:
    def __init__(self):
        self.patients = []

    def find_by_id(self, patient_id):
        for patient in self.patients:
            if patient.id.lower() == patient_id.lower():
                return patient
        return None

    def input_fee(self, message):
        while True:
            try:
                fee = int(input(message))

                if fee >= 0:
                    return fee

                print("Giá trị phải lớn hơn hoặc bằng 0!")
            except ValueError:
                print("Dữ liệu không hợp lệ!")

    def input_age(self):
        while True:
            age = input("Mời bạn nhập tuổi bệnh nhân: ").strip()

            if not age.isdigit():
                print("Tuổi phải là số nguyên!")
                continue

            age = int(age)

            if 0 <= age <= 120:
                return age

            print("Tuổi phải từ 0 đến 120!")

    def display_patient(self, patients):
        table = []

        for patient in patients:
            table.append([
                patient.id,
                patient.name,
                patient.age,
                patient.disease_name,
                f"{patient.examination_fee:,}",
                f"{patient.medicine_fee:,}",
                f"{patient.test_fee:,}",
                f"{patient.insurance_discount:,}",
                f"{patient.total_hospital_fee:,}",
                patient.fee_type
            ])

        headers = ["Mã BN","Họ tên","Tuổi","Bệnh/Lý do","Phí khám","Phí thuốc","Xét nghiệm","BH hỗ trợ","Tổng phí","Phân loại"
        ]

        print(tabulate(table, headers=headers, tablefmt="fancy_grid"))

    def show_all(self):
        if not self.patients:
            print("Danh sách bệnh nhân đang rỗng!")
            return

        self.display_patient(self.patients)

    def add_patient(self):
        while True:
            patient_id = input("Mời bạn nhập mã bệnh nhân: ").strip().upper()

            if not patient_id:
                print("Mã bệnh nhân không được để trống!")
            elif self.find_by_id(patient_id):
                print("Mã bệnh nhân đã tồn tại!")
            else:
                break

        while True:
            patient_name = input("Mời bạn nhập tên bệnh nhân: ").strip()

            if patient_name:
                break

            print("Tên bệnh nhân không được để trống!")

        age = self.input_age()

        while True:
            disease_name = input("Mời bạn nhập tên bệnh hoặc lý do khám: ").strip()

            if disease_name:
                break

            print("Không được để trống!")

        examination_fee = self.input_fee("Mời bạn nhập phí khám: ")
        medicine_fee = self.input_fee("Mời bạn nhập phí thuốc: ")
        test_fee = self.input_fee("Mời bạn nhập phí xét nghiệm: ")
        insurance_discount = self.input_fee("Mời bạn nhập tiền bảo hiểm hỗ trợ: ")

        self.patients.append(
            Patient(
                patient_id,
                patient_name,
                age,
                disease_name,
                examination_fee,
                medicine_fee,
                test_fee,
                insurance_discount
            )
        )

        print("Thêm bệnh nhân thành công!")

    def update_patient(self):
        patient_id = input("Mời bạn nhập mã bệnh nhân cần cập nhật: ").strip().upper()

        patient = self.find_by_id(patient_id)

        if not patient:
            print("Không tìm thấy bệnh nhân!")
            return

        patient.examination_fee = self.input_fee("Mời bạn nhập phí khám mới: ")
        patient.medicine_fee = self.input_fee("Mời bạn nhập phí thuốc mới: ")
        patient.test_fee = self.input_fee("Mời bạn nhập phí xét nghiệm mới: ")
        patient.insurance_discount = self.input_fee("Mời bạn nhập tiền BH hỗ trợ mới: ")

        patient.calculate_hospital_fee()
        patient.classify_fee()

        print("Cập nhật thành công!")

    def delete_patient(self):
        patient_id = input("Mời bạn nhập mã bệnh nhân cần xóa: ").strip().upper()

        patient = self.find_by_id(patient_id)

        if not patient:
            print("Không tìm thấy bệnh nhân!")
            return

        confirm = input("Bạn có chắc muốn xóa bệnh nhân này không? (Y/N): ").strip().upper()

        match confirm:
            case "Y":
                self.patients.remove(patient)
                print("Xóa thành công!")
            case "N":
                print("Đã hủy thao tác xóa!")
            case _:
                print("Lựa chọn không hợp lệ!")

    def search_patient(self):
        if not self.patients:
            print("Danh sách bệnh nhân đang rỗng!")
            return

        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()

        results = []

        for patient in self.patients:
            if (keyword in patient.name.lower() or keyword in patient.disease_name.lower()):
                results.append(patient)

        if not results:
            print("Không tìm thấy bệnh nhân phù hợp!")
            return

        self.display_patient(results)


def show_menu():
    print("""
================ MENU ================
1. Hiển thị danh sách bệnh nhân
2. Thêm bệnh nhân mới
3. Cập nhật viện phí bệnh nhân
4. Xóa bệnh nhân
5. Tìm kiếm bệnh nhân
6. Thoát
======================================
""")


manager = PatientManager()

manager.patients.append(Patient("BN001","Nguyen Van A",35,"Sot",100000,300000,200000,100000))

manager.patients.append(Patient("BN002","Tran Thi B",50,"Tim mach",500000,1500000,700000,200000))

while True:
    show_menu()
    choice = input("Nhập lựa chọn của bạn: ").strip()

    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_patient()
        case "3":
            manager.update_patient()
        case "4":
            manager.delete_patient()
        case "5":
            manager.search_patient()
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý bệnh nhân!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")