# ==========================================
# LAB 1: ĐỘ PHỨC TẠP VÀ PHÂN TÍCH THUẬT TOÁN
# MSSV: PH64180
# ==========================================

import time
import random

# ==========================================
# BÀI 1: PHÂN TÍCH ĐỘ PHỨC TẠP (Snippets 1-4)
# ==========================================

print("--- BÀI 1: PHÂN TÍCH ĐỘ PHỨC TẠP ---")

# Snippet 1 – Vòng lặp for đơn
def snippet_1(n):
    total = 0 # 1 phép gán
    for i in range(n): # lặp n lần
        total = total + 1
    return total
# Độ phức tạp: O(n)
# Giải thích: Vòng for chạy n lần, mỗi lần lặp thực hiện 1 phép tính cộng và gán (O(1)).


# Snippet 2 – Vòng lặp for lồng nhau
def snippet_2(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count
# Độ phức tạp: O(n^2)
# Giải thích: Có 2 vòng lặp for lồng nhau, mỗi vòng chạy n lần nên tổng số lần thực hiện lệnh gán là n * n = n^2 lần.


# Snippet 3 – Vòng while chia đôi n
def snippet_3(n):
    steps = 0
    while n > 0:
        n = n // 2
        steps += 1
    return steps
# Độ phức tạp: O(log n)
# Giải thích: Mỗi lần lặp giá trị n giảm đi một nửa (chia nguyên cho 2) cho đến khi n = 0, số lần chia tương đương log2(n).


# Snippet 4 – Vòng for + hàm gọi O(1)
def constant_work():
    x = 1
    y = 2
    z = x + y
    return z

def snippet_4(n):
    for i in range(n):
        constant_work()
# Độ phức tạp: O(n)
# Giải thích: Vòng for chạy n lần, mỗi lần gọi hàm constant_work() có độ phức tạp hằng số O(1), tổng cộng tốn O(n * 1) = O(n).


# ==========================================
# BÀI 2: PHÂN TÍCH ĐỘ PHỨC TẠP (Snippets 5-8)
# ==========================================

print("\n--- BÀI 2: PHÂN TÍCH ĐỘ PHỨC TẠP ---")

# Snippet 5 – Vòng for với range(i)
def snippet_5(n):
    total = 0
    for i in range(n):
        for j in range(i):
            total += 1
    return total
# Độ phức tạp: O(n^2)
# Giải thích: Vòng for trong chạy i lần (từ 0 đến n-1). Tổng số lần lặp là 0 + 1 + 2 + ... + (n-1) = n*(n-1)/2, tương ứng với độ phức tạp O(n^2).


# Snippet 6 – Vòng while + for
def snippet_6(n):
    k = 1
    total = 0
    while k < n:
        for i in range(n):
            total += 1
        k = k * 2
    return total
# Độ phức tạp: O(n log n)
# Giải thích: Vòng while chạy khoảng log2(n) lần do k tăng gấp đôi mỗi lượt. Mỗi lần chạy while, vòng for bên trong duyệt n lần, tạo nên tổng độ phức tạp O(n log n).


# Snippet 7 – Duyệt list + toán tử in (list)
def snippet_7(arr):
    count = 0
    for x in arr:
        if x in arr: # kiểm tra x có trong arr
            count += 1
    return count
# Độ phức tạp: O(n^2)
# Giải thích: Vòng for duyệt qua n phần tử của arr. Với mỗi phần tử, toán tử "in" tìm kiếm trên list tốn thời gian tuyến tính O(n), dẫn đến tổng độ phức tạp O(n^2).


# Snippet 8 – Dùng set để tối ưu phép in
def snippet_8(arr):
    s = set(arr)
    count = 0
    for x in arr:
        if x in s:
            count += 1
    return count
# Độ phức tạp: O(n)
# Giải thích: Khởi tạo set(arr) tốn O(n). Vòng for chạy n lần, phép kiểm tra "in" trên cấu trúc dữ liệu set tốn trung bình O(1), nên tổng thời gian là O(n) + n * O(1) = O(n).


# ==========================================
# BÀI 3: TỐI ƯU THUẬT TOÁN TỪ O(n^2) XUỐNG O(n)
# ==========================================

print("\n--- BÀI 3: TỐI ƯU THUẬT TOÁN ---")

# Đoạn code ban đầu (O(n^2))
def two_sum_quadratic(arr, target):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return (i, j)
    return None
# Độ phức tạp: O(n^2)
# Giải thích: Sử dụng 2 vòng lặp for lồng nhau duyệt qua mọi cặp chỉ số (i, j) với i < j. Số lần lặp tối đa là n*(n-1)/2, do đó độ phức tạp là O(n^2).


# Phiên bản tối ưu (O(n))
def two_sum_linear(arr, target):
    seen = {} # key: giá trị phần tử đã đi qua, value: chỉ số của phần tử đó
    for i in range(len(arr)):
        complement = target - arr[i]
        if complement in seen:
            return (seen[complement], i)
        seen[arr[i]] = i
    return None
# Độ phức tạp: O(n)
# Giải thích: Chỉ sử dụng một vòng lặp for duyệt qua mảng một lần. Phép kiểm tra và thêm phần tử vào dictionary (bảng băm) có độ phức tạp trung bình O(1), do đó độ phức tạp là O(n).


# Chạy thử so sánh thời gian chạy
if __name__ == "__main__":
    # Test thử tính đúng đắn của 2 thuật toán
    test_arr = [2, 7, 11, 15]
    test_target = 9
    print(f"Thử nghiệm tính đúng đắn: arr = {test_arr}, target = {test_target}")
    print(f"  two_sum_quadratic: {two_sum_quadratic(test_arr, test_target)}")
    print(f"  two_sum_linear:    {two_sum_linear(test_arr, test_target)}")
    
    print("\n--- SO SÁNH THỜI GIAN CHẠY GIỮA O(n^2) VÀ O(n) ---")
    
    # 1. Đo thời gian chạy thuật toán O(n^2) với kích thước nhỏ n = 5,000 (trường hợp xấu nhất)
    n_small = 5000
    arr_small = list(range(n_small))
    random.shuffle(arr_small)
    target_impossible = n_small * 2 # Target không thể tìm thấy để chạy hết không gian tìm kiếm
    
    print(f"Đang chạy O(n^2) với n = {n_small} (Trường hợp xấu nhất)...")
    start_time = time.perf_counter()
    res_quad = two_sum_quadratic(arr_small, target_impossible)
    time_quad = time.perf_counter() - start_time
    print(f"Kết quả O(n^2): {res_quad} - Thời gian: {time_quad:.6f} giây")
    
    # 2. Đo thời gian chạy thuật toán O(n) với cùng kích thước n = 5,000 (trường hợp xấu nhất)
    print(f"Đang chạy O(n) với n = {n_small} (Trường hợp xấu nhất)...")
    start_time = time.perf_counter()
    res_lin_small = two_sum_linear(arr_small, target_impossible)
    time_lin_small = time.perf_counter() - start_time
    print(f"Kết quả O(n): {res_lin_small} - Thời gian: {time_lin_small:.6f} giây")
    print(f"-> Thuật toán O(n) nhanh gấp {time_quad / max(time_lin_small, 1e-9):.1f} lần trên n = {n_small}")
    
    # 3. Đo thời gian chạy thuật toán O(n) với kích thước lớn n = 100,000 (trường hợp xấu nhất)
    n_large = 100000
    arr_large = list(range(n_large))
    random.shuffle(arr_large)
    target_large_impossible = n_large * 2
    
    print(f"\nĐang chạy O(n) với n = {n_large} (Trường hợp xấu nhất)...")
    start_time = time.perf_counter()
    res_lin_large = two_sum_linear(arr_large, target_large_impossible)
    time_lin_large = time.perf_counter() - start_time
    print(f"Kết quả O(n): {res_lin_large} - Thời gian: {time_lin_large:.6f} giây")
    
    print("\nKết luận: Thuật toán O(n) tối ưu vượt trội. Với n = 100,000 thuật toán O(n) chạy trong tích tắc (< 0.1s),\n"
          "trong khi thuật toán O(n^2) tốn rất nhiều thời gian ngay cả với n nhỏ (5,000).")
