import logging

logging.basicConfig(
    filename='roster_app.log',
    filemode='a',
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    level=logging.INFO
)

roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]

def calculate_actual_pay(player_dict):
    salary = player_dict["salary"]
    status = player_dict["status"]
    if status == "Active":
        return float(salary)
    elif status == "Benched":
        return float(salary * 0.5)
    return 0.0

def get_valid_salary():
    while True:
        try:
            val = float(input("Nhập mức lương hàng tháng ").strip())
            if val <= 0:
                print("Lương phải là số dương Vui lòng nhập lại")
                continue
            return val
        except ValueError:
            print("Lương phải là số Vui lòng nhập lại")
            logging.warning("Failed to sign player - Invalid salary input")

def display_roster(roster_list):
    if not roster_list:
        print("Đội hình hiện đang trống")
        return

    print("--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 75)
    
    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
            
        display_name = player.get("name", "Unknown")
        if status == "Benched":
            display_name = f"{display_name} [DỰ BỊ]"
            
        role = player.get("role", "Unknown")
        salary = player.get("salary", 0.0)
        
        print(f"{player.get('player_id', 'Unknown'):<8} | {display_name:<20} | {role:<15} | {salary:<12,} | {status}")
        
    logging.info("Coach viewed the team roster")

def sign_player(roster_list):
    print("--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ ").strip().upper()
    if not player_id:
        print("Mã tuyển thủ không được để trống")
        return

    for player in roster_list:
        if player.get("player_id") == player_id:
            print(f"Lỗi Mã tuyển thủ {player_id} đã tồn tại")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ ").strip()
    if not name:
        print("Tên tuyển thủ không được để trống")
        return

    role = input("Nhập vị trí thi đấu ").strip()
    salary = get_valid_salary()

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"Thành công Đã chiêu mộ tuyển thủ {name}")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật ").strip().upper()
    
    target_player = None
    for player in roster_list:
        if player.get("player_id") == player_id:
            target_player = player
            break

    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ {target_player.get('name')}")
    print(f"Vị trí {target_player.get('role')}")
    print(f"Lương hiện tại {target_player.get('salary', 0.0):,}")
    print(f"Trạng thái hiện tại {target_player.get('status', 'Unknown')}")
    
    print("Bạn muốn cập nhật")
    print("1 Cập nhật lương")
    print("2 Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2) ").strip()

    if choice == "1":
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới ").strip())
                if new_salary <= 0:
                    print("Lương phải là số dương Vui lòng nhập lại")
                    continue
                old_salary = target_player["salary"]
                target_player["salary"] = new_salary
                print(f"Thành công Đã cập nhật lương cho tuyển thủ {player_id}")
                logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Lương phải là số Vui lòng nhập lại")
    elif choice == "2":
        print("\nChọn trạng thái mới")
        print("1 Active")
        print("2 Benched")
        status_choice = input("Nhập lừa chọn trạng thái (1-2) ").strip()
        if status_choice == "1":
            target_player["status"] = "Active"
            print(f"Thành công Đã cập nhật trạng thái cho tuyển thủ {player_id}")
            logging.info(f"Updated player {player_id} status to Active")
        elif status_choice == "2":
            target_player["status"] = "Benched"
            print(f"Thành công Đã cập nhật trạng thái cho tuyển thủ {player_id}")
            logging.info(f"Updated player {player_id} status to Benched")
        else:
            print("Lựa chọn trạng thái không hợp lệ")
    else:
        print("Lựa chọn chức năng không hợp lệ")

def generate_payroll_report(roster_list):
    print("--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống Tổng quỹ lương 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 75)
    
    total_payroll = 0.0
    for player in roster_list:
        try:
            actual_pay = calculate_actual_pay(player)
            salary_base = player["salary"]
            status = player.get("status", "Unknown")
            name = player.get("name", "Unknown")
            player_id = player.get("player_id", "Unknown")
            
            print(f"{player_id:<8} | {name:<15} | {status:<10} | {salary_base:<12,} | {actual_pay:,}")
            total_payroll += actual_pay
            
        except KeyError as e:
            print("Lỗi Một tuyển thủ đang bị thiếu dữ liệu")
            logging.error(f"Missing key while generating payroll report {str(e)}")
            print("Tổng quỹ lương hàng tháng 0.0")
            return

    print("-" * 75)
    print(f"Tổng quỹ lương hàng tháng {total_payroll:,}")
    logging.info(f"Generated monthly payroll report. Total {total_payroll}")

def run_menu():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1 Xem đội hình thi đấu hiện tại")
        print("2 Chiêu mộ tuyển thủ mới")
        print("3 Cập nhật lương & Trạng thái thi đấu")
        print("4 Báo cáo quỹ lương hàng tháng")
        print("5 Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5) ").strip()
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("Đang đóng hệ thống")
            logging.info("System shut down safely")
            break
        else:
            print("Lựa chọn không hợp lệ Vui lòng nhập từ 1 đến 5")

if __name__ == "__main__":
    run_menu()