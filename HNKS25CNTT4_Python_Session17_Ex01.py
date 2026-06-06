raw_logs = [] 
processed_logs = []

def make_clean(data):
    """
    Làm sạch chuỗi log thô.

    Input: log_data (str): Chuỗi log do người dùng nhập.

    Return: list: Danh sách log đã loại bỏ ký tự !@#$ và tách bằng dấu ';'.
    """
       
    table = str.maketrans("", "", "!@#$")   # Tạo quy tắc xóa với phần tử 1 là các ký tự cần thay thế, 2 là ký tự thay thế tương ứng với x, 3 là các ký tự cần xóa !@#$

    clean_data = data.translate(table)   # Xóa ký tự đặc biệt

    logs = clean_data.split(";")  # Tách các log bằng dấu ;

    return [log.strip() for log in logs if log.strip()]  # duyệt từng log trong mảng logs. nếu log.strip() thì sẽ trả về log(strip())

def input_logs():
    """
    Nhập dữ liệu log từ bàn phím

    Input: Không có

    Return: None

    Chức năng: Làm sạch dữ liệu và lưu vào biến toàn cục raw_logs
    """

    global raw_logs

    print("--- NẠP DỮ LIỆU LOG ---")
    while True:
        log_data = log_data = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ").strip()

        if log_data == "":
            print("Không được để trống")
            continue
        break
    raw_logs = make_clean(log_data)
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

    print("\n--- Danh sách log hiện tại ---")
    for log in raw_logs:
        print(log)

def  filter_log():
    """
    Lọc các log nguy hiểm.

    Input: Không có

    Return: None

    Chức năng: Tìm các log chứa ERROR hoặc CRITICAL và lưu vào processed_logs
    """

    global processed_logs

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return
    
    processed_logs = [
        log for log in raw_logs
        if "error" in log.lower() or "critical" in log.lower()
    ]

    print("--- LỌC CẢNH BÁO ---")
    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm.")
        return
    
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for log in processed_logs:
        print(f"- {log}")

def encode_log():
    """
    Mã hóa địa chỉ IP trong log nguy hiểm

    Input: Không có

    Return: list: Danh sách log đã che 2 dải số cuối của IP

    Chức năng: Chuyển IP dạng 192.168.1.1 thành 192.168.*.*
    """

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    if not processed_logs:
        print("Không có log nguy hiểm để xử lý.")
        return
    
    encode_logs = []

    for log in processed_logs:
        words = log.split()     # split từng chữ trong log

        for i in range(len(words)):
            if "." in words[i]:
                parts = words[i].split(".")   # tách từng của words có chứa ., vd: 192.168.1.1 tách thành "192", "168", "1", "1"
                if len(parts) >=2:
                    words[i] = ".".join(parts[:2]) + ".*.*"   # chỉ nối 2 phần đầu với . và nối với chuỗi .*.*
        encode_logs.append(" ".join(words))

    print("--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")
    for index, log in enumerate(encode_logs):
        print(f"{index+1}. {log}")

    return encode_logs

        

def main():
    while True:
        choice = input('''
============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4): ''').strip()
        
        match choice:
            case "1":
                input_logs()

            case "2":
                filter_log()
            
            case "3":
                encode_log()

            case "4":
                print("Kết thúc chương trình, see u soon")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1-4")
main()