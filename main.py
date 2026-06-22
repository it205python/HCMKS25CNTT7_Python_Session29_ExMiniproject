from abc import ABC, abstractmethod


# Lớp trừu tượng (Abstract Base Class): BaseDevice
class BaseDevice(ABC):
    # Thuộc tính lớp (Class Attributes):
    # factory_name = "Rikkei Smart Factory"
    # base_maintenance_cost = 1000000 (Chi phí bảo trì cơ bản cố định/lần tính bằng VND).
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000

    # Thuộc tính ẩn(Private Attribute):
    # __operating_hours (Số giờ vận hành tích lũy của thiết bị, khởi tạo ban đầu = 0).

    def __init__(self, id, name):
        super().__init__()
        self._id = id
        self._name = name
        self.__operating_hours = 0

    @property
    def id(self):
        return self._id

    @id.setter
    def id(self, id: str):
        self._id = id.strip().upper()

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name: str):
        self._name = name.strip().upper()

    # Cơ chế đóng gói(Properties):
    # Định nghĩa @ property operating_hours để đọc giá trị số giờ chạy hiện tại.
    # Tuyệt đối không thiết kế hàm setter nhằm chặn hành vi thao túng,
    # sửa đổi khống thời gian làm việc từ bên ngoài.

    @property
    def operating_hours(self):
        return self.__operating_hours

    # Phương thức trừu tượng(Abstract Methods):
    # @abstractmethod track_performance(self):
    # Đo lường hiệu suất hoặc tính toán mức độ hao mòn thiết bị.

    @abstractmethod
    def track_performance(self):
        pass

    # @abstractmethod run_diagnostic(self):
    # Kích hoạt quy trình tự chẩn đoán lỗi hệ thống.

    @abstractmethod
    def run_diagnostic(self):
        pass

    # Nạp chồng toán tử(Operator Overloading):
    # Nạp chồng toán tử cộng __add__:
    # Cho phép cộng số giờ vận hành(operating_hours) của hai đối tượng thiết bị bất kỳ.
    # Kết quả trả về là tổng số giờ chạy(Kiểu số thực hoặc số nguyên)
    # nhằm phục vụ tính toán tổng thời gian tải của một dây chuyền hoặc phân xưởng.

    def __add__(self, other):
        return self.operating_hours + other.operating_hours

    # Nạp chồng toán tử so sánh nhỏ hơn __lt__(Less Than):
    # Cho phép so sánh trực tiếp số giờ vận hành giữa hai thực thể thiết bị.
    # Trả về True nếu thiết bị hiện tại có số giờ chạy ít hơn thiết bị đối ứng và ngược lại.

    def __lt__(self, other):
        if (self.operating_hours < other.operating_hours):
            return True
        return False

    # Phương thức tĩnh & Phương thức lớp(Static & Class Methods)
    # Static Method validate_device_code(device_code):
    # Thiết kế độc lập tại lớp cha để kiểm tra tính hợp lệ của mã thiết bị
    # đầu vào. Mã hợp lệ phải tuân thủ định dạng chuỗi gồm đúng 10 ký tự và
    # bắt đầu bằng tiền tố quy định của nhà máy(Ví dụ: "IOT1234567").

    @staticmethod
    def validate_device_code(device_code: str):
        if (len(device_code) != 10 or not device_code.startswith("IOT")):
            return False
        return True

    # Class Method update_maintenance_cost(cls, new_cost):
    # Cho phép quản trị viên tác động trực tiếp vào lớp để thay đổi mức chi phí
    # bảo trì cơ bản (base_maintenance_cost) chung cho toàn bộ các thiết bị
    # trực thuộc hệ thống.

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost

# Lớp con cấp 1 (Subclass 1): ProductionRobot, Kế thừa trực tiếp từ BaseDevice
# Kế thừa trực tiếp từ BaseDevice để quản lý các cánh tay robot
# và robot cộng tác(Cobots) trên dây chuyền lắp ráp.


class ProductionRobot(BaseDevice):
    # Thuộc tính thực thể(Instance Attributes):
    # Khởi tạo bổ sung completed_products(Số lượng sản phẩm robot đã hoàn thiện).
    # Sử dụng hàm super().__init__()
    # để chuyển giao các tham số định danh(Mã thiết bị, tên thiết bị) lên lớp cha. -> 22->37
    def __init__(self, id, name, completed_products):
        super().__init__(id, name)
        self.completed_products = completed_products

    # Ghi đè phương thức(Method Overriding):
    # track_performance():
    # Trả về tỷ lệ hiệu suất máy móc tổng thể(OEE) dựa trên công thức:
    # completed_products / (operating_hours * 50)(Giả định công suất tiêu chuẩn là 50 sản phẩm/giờ).

    def track_performance(self):
        if (self.operating_hours == 0):
            raise ZeroDivisionError("Không được phép chia cho 0")
        return self.completed_products / (self.operating_hours * 50)

    # run_diagnostic():
    # Trả về chuỗi thông tin trạng thái kỹ thuật dựa trên số lượng sản phẩm đã làm.
    # Nếu completed_products > 10000, hệ thống tự động trả về cảnh báo cần bảo dưỡng cơ khí.

    def run_diagnostic(self):
        if (self.completed_products > 10000):
            return "Cần bảo dưỡng cơ khí"
        return "Hoạt động bình thường"


# Lớp con cấp 1 (Subclass 2): ThermalSensor
# Kế thừa trực tiếp từ BaseDevice để quản lý các cảm biến nhiệt độ
# tại các lò nung hoặc phòng máy chủ.
class ThermalSensor(BaseDevice):
    # Thuộc tính thực thể(Instance Attributes):
    # Khởi tạo bổ sung current_temperature(Nhiệt độ hiện tại ghi nhận từ
    # cảm biến) và safety_threshold(Ngưỡng nhiệt độ an toàn tối đa cho phép
    # của phân khu, ví dụ: 80.0 độ C).
    def __init__(self, id, name, current_temperature, safety_threshold):
        super().__init__(id, name)
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    # Ghi đè phương thức(Method Overriding) & Nghiệp vụ biên:
    # track_performance():
    # Trả về mức độ chênh lệch nhiệt độ so với ngưỡng an toàn.

    def track_performance(self):
        return self.current_temperature - self.safety_threshold

    # run_diagnostic():
    # Kiểm tra logic điều kiện. Nếu current_temperature > safety_threshold,
    # hệ thống lập tức cưỡng bức chuyển trạng thái thiết bị sang diện cảnh báo
    # nguy hiểm cấp 1.

    def run_diagnostic(self):
        if (self.current_temperature > self.safety_threshold):
            return "Cảnh báo nguy hiểm cấp 1"
        return "An toàn"


# Lớp đa kế thừa(Multiple Inheritance Subclass): HybridSmartActuator
# Dòng thiết bị lai cao cấp thế hệ mới
# (Thiết bị truyền động thông minh tích hợp cảm biến nhiệt)
# kế thừa đồng thời từ cả ProductionRobot và ThermalSensor.
class HybridSmartActuator(ProductionRobot, ThermalSensor):
    def __init__(self, id, name, completed_products, current_temperature, safety_threshold):
        super().__init__(id, name, completed_products)
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold

    # Tích hợp đa năng:
    # Khi phương thức track_performance() hoặc run_diagnostic()
    # được gọi từ thực thể này, hệ thống phải chạy logic tổng hợp:
    # vừa đánh giá năng suất sản lượng của Robot, vừa quét kiểm tra
    # biên độ nhiệt an toàn của Cảm biến nhiệt.

    def track_performance(self):
        robot_per = ProductionRobot.track_performance(self)
        sensor_per = ThermalSensor.track_performance(self)
        return f"Hiệu suất Robot: {robot_per} | Chênh lệch nhiệt độ: {sensor_per}"

    def run_diagnostic(self):
        robot_status = ProductionRobot.run_diagnostic(self)
        sensor_status = ThermalSensor.run_diagnostic(self)
        return f"{robot_status} | {sensor_status}"


class MQTTEngineGateway:
    def process_stream(self, device):
        print("[Hệ thống MQTT Engine]: Đang khởi tạo băng thông kết nối dữ liệu IoT...")
        return f"Dữ liệu của thiết bị {device.id} đã được đóng gói và xuất chuỗi luồng thành công."


class ERPReportGateway:
    def process_stream(self, device):
        return f"[ERP System]: Đồng bộ thiết bị {device.id} vào hệ thống quản trị thành công."


def menu():
    title = " RIKKEI SMART FACTORY IOT SIMULATOR ".center(50, "=")
    print(f"""{title}
1. Đăng ký & khởi tạo thiết bị IoT mới
2. Xem thông tin thiết bị & thứ tự kế thừa (MRO)
3. Check-in giờ vận hành & Cập nhật chỉ số hiệu suất (Đa hình)
4. Thực thi quy trình tự chấn đoán kỹ thuật (Diagnostic)
5. Cộng gộp thời gian tải & so sánh hao mòn (Operator Overloading)
6. Xuất dữ liệu vận hành ra cộng ngoại vi (Duck Typing)
7. Thoát chương trình
{len(title) * "="}""")


def export_telemetry_data(data_gateway, device_object):
    try:
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        result = data_gateway.process_stream(device_object)
        print(result)
    except AttributeError:
        print("[Lỗi] (ERR-IOT-07): Cổng ngoại vi không hỗ trợ process_stream()!")


def main():
    devices_list = []
    current_device = None

    while True:
        menu()
        user_choice = input("Chọn chức năng (1-7): ")
        match user_choice:
            case "1":
                user_choice_mini = input("""--- ĐĂNG KÝ THIẾT BỊ IOT MỚI ---
1. Production Robot (Robot sản xuất lắp ráp)
2. Thermal Sensor (Cảm biến nhiệt độ)
3. Hybrid Smart Actuator (Thiết bị truyền động lai)
Chọn phân loại thiết bị (1-3): """)
                match user_choice_mini:
                    case "1":
                        while True:
                            device_id = input(
                                "Nhập mã thiết bị: ").strip().upper()
                            if (BaseDevice.validate_device_code(device_id)):
                                break
                            print(
                                "[Lỗi] Mã thiết bị không hợp lệ! Mã phải gồm 10 ký tự và bắt đầu bằng 'IOT'.")

                        while True:
                            device_name = input("Nhập tên thiết bị: ").strip()
                            if device_name:
                                break
                            print("Tên thiết bị không được để trống!")

                        while True:
                            try:
                                completed_products = int(
                                    input("Nhập số lượng sản phẩm đã hoàn thành: "))
                                if completed_products >= 0:
                                    break
                                print("Số lượng sản phẩm phải >= 0!")
                            except ValueError:
                                print("Vui lòng nhập số nguyên!")

                        device = ProductionRobot(
                            device_id,
                            device_name,
                            completed_products
                        )
                        devices_list.append(device)
                        current_device = device
                        print("Đăng ký Robot sản xuất thành công!")
                    case "2":
                        while True:
                            device_id = input(
                                "Nhập mã thiết bị: ").strip().upper()
                            if BaseDevice.validate_device_code(device_id):
                                break
                            print(
                                "[Lỗi] Mã thiết bị không hợp lệ! Mã phải gồm 10 ký tự và bắt đầu bằng 'IOT'.")

                        while True:
                            device_name = input("Nhập tên thiết bị: ").strip()
                            if device_name:
                                break
                            print("Tên thiết bị không được để trống!")

                        while True:
                            try:
                                current_temperature = float(
                                    input("Nhập nhiệt độ hiện tại (°C): "))
                                break
                            except ValueError:
                                print("Vui lòng nhập số!")

                        while True:
                            try:
                                safety_threshold = float(
                                    input("Nhập ngưỡng nhiệt độ an toàn (°C): "))
                                if safety_threshold > 0:
                                    break
                                print("Ngưỡng nhiệt độ phải lớn hơn 0!")
                            except ValueError:
                                print("Vui lòng nhập số!")

                        device = ThermalSensor(
                            device_id,
                            device_name,
                            current_temperature,
                            safety_threshold
                        )

                        devices_list.append(device)
                        current_device = device
                        print("Đăng ký Cảm biến nhiệt thành công!")
                    case "3":
                        while True:
                            device_id = input(
                                "Nhập mã thiết bị: ").strip().upper()
                            if BaseDevice.validate_device_code(device_id):
                                break
                            print(
                                "[Lỗi] Mã thiết bị không hợp lệ! Mã phải gồm 10 ký tự và bắt đầu bằng 'IOT'.")

                        while True:
                            device_name = input("Nhập tên thiết bị: ").strip()
                            if device_name:
                                break
                            print("Tên thiết bị không được để trống!")

                        while True:
                            try:
                                completed_products = int(
                                    input("Nhập số lượng sản phẩm đã hoàn thành: "))
                                if completed_products >= 0:
                                    break
                                print("Số lượng sản phẩm phải >= 0!")
                            except ValueError:
                                print("Vui lòng nhập số nguyên!")

                        while True:
                            try:
                                current_temperature = float(
                                    input("Nhập nhiệt độ hiện tại (°C): "))
                                break
                            except ValueError:
                                print("Vui lòng nhập số!")

                        while True:
                            try:
                                safety_threshold = float(
                                    input("Nhập ngưỡng nhiệt độ an toàn (°C): "))
                                if safety_threshold > 0:
                                    break
                                print("Ngưỡng nhiệt độ phải lớn hơn 0!")
                            except ValueError:
                                print("Vui lòng nhập số!")

                        device = HybridSmartActuator(
                            device_id,
                            device_name,
                            completed_products,
                            current_temperature,
                            safety_threshold
                        )
                        devices_list.append(device)
                        current_device = device
                        print("Đăng ký Thiết bị truyền động lai thành công!")
                    case _:
                        print("Lựa chọn không hợp lệ")
            case "2":
                if current_device is None:
                    print(
                        "[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
                    continue

                print("--- THÔNG TIN THIẾT BỊ HIỆN TẠI ---")
                print(f"Loại thiết bị: {type(current_device).__name__}")
                print(f"Nhà máy: {BaseDevice.factory_name}")
                print(f"Mã thiết bị: {current_device.id}")
                print(f"Tên thiết bị: {current_device.name}")
                print(f"Số giờ vận hành: {current_device.operating_hours} giờ")

                if isinstance(current_device, ProductionRobot):
                    print(
                        f"Sản phẩm hoàn thành: {current_device.completed_products} sản phẩm")
                if isinstance(current_device, ThermalSensor):
                    print(
                        f"Nhiệt độ hiện tại: {current_device.current_temperature} độ C")

                print(
                    f"[Hệ thống MRO]: {' -> '.join([cls.__name__ for cls in type(current_device).__mro__])}")
            case "3":
                if current_device is None:
                    print(
                        "[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
                    continue

                print("--- GHI NHẬN SỐ LIỆU VẬN HÀNH ---")
                while True:
                    try:
                        new_hours = float(
                            input("Nhập số giờ chạy mới phát sinh: "))
                        if new_hours > 0:
                            break
                        print("[Lỗi] (ERR-IOT-03): Giá trị phải lớn hơn 0!")
                    except ValueError:
                        print(
                            "[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.")

                current_device._BaseDevice__operating_hours += new_hours

                if isinstance(current_device, ProductionRobot):
                    while True:
                        try:
                            add_products = int(
                                input("Nhập số lượng sản phẩm hoàn thành mới bổ sung: "))
                            if add_products >= 0:
                                break
                            print("Số sản phẩm phải >= 0!")
                        except ValueError:
                            print("[Lỗi] (ERR-IOT-03): Dữ liệu không hợp lệ!")

                    current_device.completed_products += add_products

                elif isinstance(current_device, ThermalSensor):
                    while True:
                        try:
                            new_temp = float(
                                input("Nhập nhiệt độ hiện tại (°C): "))
                            break
                        except ValueError:
                            print("[Lỗi] (ERR-IOT-03): Dữ liệu không hợp lệ!")
                    current_device.current_temperature = new_temp
                elif isinstance(current_device, HybridSmartActuator):
                    while True:
                        try:
                            add_products = int(
                                input("Nhập số lượng sản phẩm hoàn thành mới bổ sung: "))
                            if add_products >= 0:
                                break
                            print("Số sản phẩm phải >= 0!")
                        except ValueError:
                            print("[Lỗi] (ERR-IOT-03): Dữ liệu không hợp lệ!")
                    while True:
                        try:
                            new_temp = float(
                                input("Nhập nhiệt độ hiện tại (°C): "))
                            break
                        except ValueError:
                            print("[Lỗi] (ERR-IOT-03): Dữ liệu không hợp lệ!")
                    current_device.completed_products += add_products
                    current_device.current_temperature = new_temp

                result = current_device.track_performance()
                print("[Thành công]: Đã cập nhật số liệu vận hành.")
                print(
                    f"Tổng số giờ chạy tích lũy: {current_device.operating_hours} giờ.")
                print(f"Chỉ số hiệu suất thiết bị tổng thể: {result}")
            case "4":
                if current_device is None:
                    print(
                        "[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.")
                    continue

                print("--- QUY TRÌNH TỰ CHẨN ĐOÁN LỖI KỸ THUẬT ---")
                result = current_device.run_diagnostic()
                warning = False
                warning_msg = ""

                if type(current_device).__name__ == "ThermalSensor":
                    if current_device.current_temperature > current_device.safety_threshold:
                        warning = True
                        warning_msg = f"Nhiệt độ hiện tại: {current_device.current_temperature} độ C / Ngưỡng an toàn: {current_device.safety_threshold} độ C"

                elif type(current_device).__name__ == "HybridSmartActuator":
                    if current_device.current_temperature > current_device.safety_threshold:
                        warning = True
                        warning_msg = f"Nhiệt độ hiện tại: {current_device.current_temperature} độ C / Ngưỡng an toàn: {current_device.safety_threshold} độ C"

                if warning or "Cần" in str(result) or "Nguy hiểm" in str(result):
                    print(
                        "[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")

                print(f"Kết quả chẩn đoán: {result}")
                cost = BaseDevice.base_maintenance_cost

                if type(current_device).__name__ == "ProductionRobot":
                    if current_device.completed_products > 10000:
                        cost += 500000
                elif type(current_device).__name__ == "ThermalSensor":
                    if current_device.current_temperature > current_device.safety_threshold:
                        cost += 300000
                elif type(current_device).__name__ == "HybridSmartActuator":
                    if current_device.completed_products > 10000:
                        cost += 500000
                    if current_device.current_temperature > current_device.safety_threshold:
                        cost += 300000
                print(
                    f"Định mức chi phí bảo trì hệ thống dự kiến: {cost:,} VND")
            case "5":
                if current_device is None:
                    print("[Lỗi] (ERR-IOT-02): Chưa có thiết bị đang hoạt động!")
                    continue

                print("--- KIỂM KÊ & SO SÁNH TẢI (OPERATOR OVERLOADING) ---")
                print(
                    f"Thiết bị hiện tại (A): {current_device.id} (Số giờ chạy: {current_device.operating_hours} giờ)")

                print("\nDanh sách thiết bị có sẵn:")
                for d in devices_list:
                    if d.id != current_device.id:
                        print(f"- {d.id}")
                target_id = input(
                    "\nChọn mã thiết bị đối ứng (B): ").strip().upper()
                target_device = None
                for d in devices_list:
                    if d.id == target_id:
                        target_device = d
                        break
                if target_device is None:
                    print(
                        "[Lỗi] (ERR-IOT-05): Không tìm thấy thiết bị đối ứng trong hệ thống!")
                    continue
                try:
                    if current_device < target_device:
                        print(
                            "[Kết quả So sánh (__lt__)]: Hao mòn (số giờ chạy) của thiết bị A ÍT HƠN thiết bị B.")
                    else:
                        print(
                            "[Kết quả So sánh (__lt__)]: Hao mòn (số giờ chạy) của thiết bị A LỚN HƠN hoặc BẰNG thiết bị B.")
                    total_time = current_device + target_device
                    print(
                        f"[Kết quả Tổng hợp (__add__)]: Tổng thời gian tải vận hành của cả 2 thiết bị là: {total_time} giờ.")
                except Exception:
                    print(
                        "[Lỗi] (ERR-IOT-06): Thiết bị không hợp lệ để thực hiện toán tử!")
            case "6":
                if current_device is None:
                    print("[Lỗi] (ERR-IOT-02): Chưa có thiết bị đang hoạt động!")
                    continue

                print("--- XUẤT DỮ LIỆU VẬN HÀNH RA CỔNG NGOẠI VI ---")
                print("1. Xuất dữ liệu qua cổng MQTT (Cloud Stream)")
                print("2. Đồng bộ số liệu vào hệ thống quản trị ERP")
                choice = input("Chọn cổng kết nối ngoại vi (1-2): ").strip()

                match choice:
                    case "1":
                        gateway = MQTTEngineGateway()
                    case "2":
                        gateway = ERPReportGateway()
                    case _:
                        print("[Lỗi] (ERR-IOT-06): Lựa chọn không hợp lệ!")
                        continue
                export_telemetry_data(gateway, current_device)
            case "7":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống Quản lý Thiết bị Rikkei Smart Factory IoT Pro!")
                break
            case _:
                print(
                    "[Lỗi] (ERR-IOT-06): Lựa chọn không hợp lệ! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 7.")


if __name__ == "__main__":
    main()
