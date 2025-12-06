import multiprocessing
import time
import random

# === BUBBLE SORT ===

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j]["diem"] > arr[j + 1]["diem"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Hàm xử lý mỗi process
def bubble_sort_process(sub_arr, conn):
    bubble_sort(sub_arr)
    conn.send(sub_arr)
    conn.close()

# Hàm chia mảng và xử lý song song bằng 4 process
def bubble_sort_multiprocessing(arr):
    n = len(arr)
    chunk_size = n // 4
    processes = []
    parent_conns = []

    # Chia mảng thành 4 phần và tạo 4 process
    for i in range(4):
        start = i * chunk_size
        end = (i + 1) * chunk_size if i < 3 else n
        sub_arr = arr[start:end]

        parent_conn, child_conn = multiprocessing.Pipe()
        p = multiprocessing.Process(target=bubble_sort_process, args=(sub_arr, child_conn))
        processes.append(p)
        parent_conns.append(parent_conn)
        p.start()

    # Thu nhận kết quả từ các process
    sorted_parts = []
    for conn in parent_conns:
        sorted_parts += conn.recv()

    # Đợi các process hoàn tất
    for p in processes:
        p.join()

    # Gộp lại và sắp xếp toàn bộ
    bubble_sort(sorted_parts)
    return sorted_parts

# === DANH SÁCH SINH VIÊN ===

def tao_danh_sach_sv(so_luong):
    return [{"ma": f"SV{i:04}", "diem": round(random.uniform(0, 10), 2)} for i in range(1, so_luong + 1)]

def phan_loai_hoc_luc(ds):
    hoc_luc = {"Gioi": 0, "Kha": 0, "Trung binh": 0, "Yeu": 0}
    for sv in ds:
        d = sv["diem"]
        if d >= 8.0:
            hoc_luc["Gioi"] += 1
        elif d >= 6.5:
            hoc_luc["Kha"] += 1
        elif d >= 5.0:
            hoc_luc["Trung binh"] += 1
        else:
            hoc_luc["Yeu"] += 1
    return hoc_luc

def tim_kiem_sv_theo_ma(ds, ma_sv):
    for sv in ds:
        if sv["ma"] == ma_sv:
            print(f"\nTìm thấy sinh viên {sv['ma']} - {sv['diem']} điểm")
            return
    print(f"\nKhông tìm thấy sinh viên có mã {ma_sv}")

# === CHƯƠNG TRÌNH CHÍNH ===

if __name__ == "__main__":
    so_sv = 9999
    danh_sach = tao_danh_sach_sv(so_sv)

    print("Danh sách 10 sinh viên đầu tiên (trước sắp xếp):")
    for i in range(10):
        print(f"{danh_sach[i]['ma']} - {danh_sach[i]['diem']} điểm")

    # Sắp xếp bằng multiprocessing
    start = time.time()
    danh_sach = bubble_sort_multiprocessing(danh_sach)
    sort_time = time.time() - start

    print("\nTop 15 sinh viên có điểm cao nhất:")
    for sv in danh_sach[-15:][::-1]:
        print(f"{sv['ma']} - {sv['diem']} điểm")

    diem_max = danh_sach[-1]["diem"]
    sv_max_list = [sv for sv in danh_sach if sv["diem"] == diem_max]
    print(f"\nSinh viên có điểm cao nhất ({diem_max} điểm):")
    for sv in sv_max_list:
        print(f"- {sv['ma']} - {sv['diem']} điểm")

    print("\nThống kê học lực:")
    hoc_luc = phan_loai_hoc_luc(danh_sach)
    for loai, so_luong in hoc_luc.items():
        print(f"- {loai}: {so_luong} sinh viên")

    print(f"\nThời gian sắp xếp (Bubble Sort song song – 4 process): {sort_time:.6f} giây")

    tim_sv = input("Nhập mã sinh viên cần tìm: ")
    tim_kiem_sv_theo_ma(danh_sach, tim_sv)
