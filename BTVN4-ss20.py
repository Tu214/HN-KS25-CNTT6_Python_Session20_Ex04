"""
PHẦN 1: TÀI LIỆU PHÂN TÍCH THIẾT KẾ (ARCHITECTURE & CODE REVIEW)

1. Kế hoạch Tái cấu trúc (Refactoring Plan - PEP 8 & Clean Code):
   - Quy tắc đặt tên (Naming Conventions): Thay thế toàn bộ các biến viết tắt vô nghĩa 
     (ds, p, l) thành tên tự giải thích (roster_list, player_dict, current_salary) 
     theo định dạng snake_case cho hàm/biến.
   - Nguyên tắc đơn nhiệm (Single Responsibility Principle): Tách biệt logic tính lương 
     thực nhận của từng tuyển thủ ra một hàm độc lập `calculate_actual_pay(player_dict)` 
     để dễ dàng viết kịch bản Unit Test.
   - Sử dụng Docstrings: Thêm chú thích đầy đủ cho từng hàm để mô tả chức năng, 
     tham số đầu vào và giá trị trả về.

2. Chiến lược ghi nhật ký (Logging Strategy):
   - Tên file log vĩnh viễn: "roster_app.log"
   - Định dạng cấu trúc log chuẩn: [Thời gian] - [Cấp độ] - [Thông điệp]
     Format cụ thể: "%(asctime)s - %(levelname)s - %(message)s"
   - Cấp độ log ứng dụng: Dùng INFO để ghi nhận thao tác thành công của HLV và 
     WARNING/ERROR để ghi lại các trường hợp nhập sai dữ liệu hoặc lỗi khuyết Key dữ liệu.

3. Phân tích hàm update_player_status(roster_list):
   - Input: roster_list (Danh sách các dictionary chứa thông tin toàn bộ tuyển thủ).
   - Output: Không trả về giá trị (Chỉnh sửa trực tiếp - Mutable object trên bộ nhớ RAM).
   - Exceptions & Cách bẫy:
     + Nhập lương là chữ -> Bẫy lỗi bằng ValueError qua khối lệnh try-except.
     + Nhập số tiền âm/bằng 0 -> Sử dụng mệnh đề điều kiện if-else trong vòng lặp 
       while True để ép người dùng nhập lại cho đến khi thỏa mãn > 0.
   - Mã giả (Pseudocode):
     BƯỚC 1: Nhập vào mã tuyển thủ cần tìm (Chuẩn hóa bằng .strip().upper()).
     BƯỚC 2: Duyệt danh sách tìm tuyển thủ. Nếu không thấy -> Ghi log WARNING -> Kết thúc.
     BƯỚC 3: Nếu tìm thấy, hiển thị menu con: 1. Cập nhật lương | 2. Cập nhật trạng thái.
     BƯỚC 4: Nếu chọn 1 -> Vòng lặp nhập lương mới. Ép kiểu số thực (float). Bẫy lỗi 
             ValueError và số âm. Thành công -> Lưu dữ liệu -> Ghi log INFO.
     BƯỚC 5: Nếu chọn 2 -> Cho chọn trạng thái Active (1) hoặc Benched (2) -> Lưu thông tin.
"""

import logging

logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

roster_db = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]


def calculate_actual_pay(player_dict: dict) -> float:
    """
    Hàm phụ trợ tính toán số lương thực nhận dựa trên trạng thái thi đấu.
    Tuyển thủ Active nhận 100%, tuyển thủ Benched chỉ nhận 50% lương gốc.
    """
    if "salary" not in player_dict or "status" not in player_dict:
        raise KeyError("Thiếu trường dữ liệu 'salary' hoặc 'status'")
        
    base_salary = float(player_dict["salary"])
    status = player_dict.get("status", "Unknown")
    
    if status == "Benched":
        return base_salary * 0.5
    return base_salary

def display_roster(roster_list):
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return
        
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 75)
    
    for player in roster_list:
        status = player.get("status", "Unknown")
        player_id = player.get("player_id", "N/A")
        name = player.get("name", "N/A")
        role = player.get("role", "N/A")
        salary = player.get("salary", 0.0)
        
        display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
        print(f"{player_id:<8} | {display_name:<20} | {role:<15} | {salary:,.1f}      | {status}")
        
    logging.info("Coach viewed the team roster.")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    if any(p.get("player_id") == player_id for p in roster_list):
        print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return
        
    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")
            
    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name.title()}.")
    logging.info(f"Signed new player {name.title()} with salary {salary}")

def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    found_player = None
    for p in roster_list:
        if p.get("player_id") == player_id:
            found_player = p
            break
    if not found_player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return
        
    print(f"\nTuyển thủ: {found_player['name']}")
    print(f"Vị trí: {found_player['role']}")
    print(f"Lương hiện tại: {found_player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {found_player['status']}")
    print("\nBạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    sub_choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    match sub_choice:
        case "1":
            while True:
                try:
                    new_salary = float(input("Nhập mức lương mới: ").strip())
                    if new_salary <= 0:
                        print("Lương phải là số dương. Vui lòng nhập lại.")
                        continue
                    old_salary = found_player['salary']
                    found_player['salary'] = new_salary
                    print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                    logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                    break
                except ValueError:
                    print("Lương nhập vào không đúng định dạng số!")
        case "2":
            print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
            status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
            old_status = found_player['status']
            if status_choice == "1":
                found_player['status'] = "Active"
            elif status_choice == "2":
                found_player['status'] = "Benched"
            else:
                print("Lựa chọn sai, giữ nguyên trạng thái cũ.")
                return
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} status from {old_status} to {found_player['status']}")
        case _:
            print("Lựa chọn không hợp lệ.")

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 75)
    
    total_payroll = 0.0
    try:
        for player in roster_list:
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            print(f"{player['player_id']:<8} | {player['name']:<15} | {player['status']:<10} | {player['salary']:<12:,.1f} | {actual_pay:,.1f}")
            
        print("-" * 75)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")
    except KeyError as e:
        print("-" * 75)
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 75)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {e}")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_roster(roster_db)
            case "2":
                sign_player(roster_db)
            case "3":
                update_player_status(roster_db)
            case "4":
                generate_payroll_report(roster_db)
            case "5":
                print("\nĐã tắt hệ thống quản lý Rikkei Esports. Tạm biệt!")
                logging.info("Roster management system closed.")
                break
            case _:
                print("\nLựa chọn không hợp lệ! Vui lòng thao tác từ 1 đến 5.")

if __name__ == "__main__":
    main()