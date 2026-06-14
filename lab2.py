# =================================================================
# LAB 2: ĐỆ QUY VÀ CHIA ĐỂ TRỊ
# MSSV: PH64180
# Ghi chú: Mã nguồn này được comment chi tiết chức năng trên từng dòng
# =================================================================

import time     # Nhập thư viện time để đo thời gian chạy
import random   # Nhập thư viện random để sinh dữ liệu ngẫu nhiên

# =================================================================
# BÀI 1: VIẾT HÀM ĐỆ QUY CƠ BẢN
# =================================================================

print("--- BÀI 1: VIẾT HÀM ĐỆ QUY CƠ BẢN ---") # In tiêu đề Bài 1 ra màn hình

# --- Hàm 1: Tính tổng từ 1 đến n ---
def sum_to_n(n): # Định nghĩa hàm sum_to_n nhận đầu vào là số nguyên n
    # Base case: Nếu n bằng 0, trả về 0 ngay lập tức (điểm dừng đệ quy)
    if n == 0: # Kiểm tra điều kiện dừng: n có bằng 0 không
        return 0 # Trả về kết quả là 0
    # Base case: Nếu n bằng 1, trả về 1 ngay lập tức (điểm dừng đệ quy)
    if n == 1: # Kiểm tra điều kiện dừng tiếp theo: n có bằng 1 không
        return 1 # Trả về kết quả là 1
    # Recursive case: cộng n với tổng các số từ 1 đến n-1 (gọi lại chính nó)
    return n + sum_to_n(n - 1) # Thực hiện cộng n với sum_to_n(n-1) và trả về kết quả
# Độ phức tạp: O(n)
# Giải thích: Hàm gọi đệ quy n lần, mỗi lần chỉ thực hiện một phép tính cộng.

# Thử nghiệm hàm sum_to_n
print(f"Tổng từ 1 đến 5: {sum_to_n(5)}")   # Gọi hàm tính tổng đến 5 và in kết quả (mong muốn: 15)
print(f"Tổng từ 1 đến 10: {sum_to_n(10)}") # Gọi hàm tính tổng đến 10 và in kết quả (mong muốn: 55)


# --- Hàm 2: Tính n mũ k (power) ---
def power(n, k): # Định nghĩa hàm power nhận cơ số n và số mũ k làm đầu vào
    # Base case 1: k = 0, mọi số (khác 0) mũ 0 đều bằng 1
    if k == 0: # Kiểm tra xem số mũ k có bằng 0 hay không
        return 1 # Trả về kết quả là 1 nếu số mũ bằng 0
    # Base case 2: n = 0, cơ số 0 mũ bất kỳ số dương nào cũng bằng 0
    if n == 0: # Kiểm tra xem cơ số n có bằng 0 hay không
        return 0 # Trả về kết quả là 0 nếu cơ số bằng 0
    # Recursive case: n^k = n * n^(k-1)
    return n * power(n, k - 1) # Nhân n với kết quả đệ quy của power(n, k - 1) và trả về
# Độ phức tạp: O(k)
# Giải thích: Hàm gọi đệ quy k lần tương ứng với giá trị số mũ giảm dần về 0.

# Thử nghiệm hàm power
print(f"2 mũ 5: {power(2, 5)}") # Gọi hàm tính 2^5 và in kết quả ra màn hình (mong muốn: 32)
print(f"3 mũ 4: {power(3, 4)}") # Gọi hàm tính 3^4 và in kết quả ra màn hình (mong muốn: 81)
print(f"5 mũ 0: {power(5, 0)}") # Gọi hàm tính 5^0 và in kết quả ra màn hình (mong muốn: 1)


# --- Hàm 3: Đảo chuỗi (reverse string) ---
def reverse_string(s): # Định nghĩa hàm reverse_string nhận tham số đầu vào là một chuỗi s
    # Base case: Nếu chuỗi rỗng hoặc chỉ có 1 ký tự thì không cần đảo
    if len(s) <= 1: # Kiểm tra xem độ dài chuỗi s có nhỏ hơn hoặc bằng 1 không
        return s # Trả về chính chuỗi s đó
    # Recursive case: Đảo ngược phần còn lại của chuỗi rồi ghép ký tự đầu tiên ra cuối
    return reverse_string(s[1:]) + s[0] # Đệ quy đảo chuỗi từ ký tự thứ 2, nối với ký tự đầu s[0]
# Độ phức tạp: O(n) với n = len(s)
# Giải thích: Hàm gọi đệ quy n lần để tách từng ký tự đầu của chuỗi con ra ghép ở cuối.

# Thử nghiệm hàm reverse_string
print(f"Đảo chuỗi 'hello': '{reverse_string('hello')}'")   # Gọi hàm đảo chuỗi 'hello' (mong muốn: 'olleh')
print(f"Đảo chuỗi 'python': '{reverse_string('python')}'") # Gọi hàm đảo chuỗi 'python' (mong muốn: 'nohtyp')
print(f"Đảo chuỗi 'a': '{reverse_string('a')}'")           # Gọi hàm đảo chuỗi 'a' (mong muốn: 'a')
print(f"Đảo chuỗi rỗng: '{reverse_string('')}'")           # Gọi hàm đảo chuỗi rỗng '' (mong muốn: '')


# --- Hàm 4: Kiểm tra palindrome ---
def is_palindrome(s): # Định nghĩa hàm is_palindrome nhận đầu vào là chuỗi s
    # Base case: Chuỗi rỗng hoặc có 1 ký tự luôn là đối xứng
    if len(s) <= 1: # Kiểm tra xem độ dài chuỗi s có nhỏ hơn hoặc bằng 1 không
        return True # Trả về True ngay lập tức
    # So sánh ký tự đầu tiên s[0] và ký tự cuối cùng s[-1]
    if s[0] != s[-1]: # Nếu ký tự đầu khác ký tự cuối cùng
        return False # Trả về False vì không đối xứng
    # Recursive case: Đệ quy kiểm tra phần giữa của chuỗi (bỏ đi ký tự đầu và cuối)
    return is_palindrome(s[1:-1]) # Gọi đệ quy với chuỗi con s[1:-1] từ chỉ số 1 đến trước ký tự cuối
# Độ phức tạp: O(n) với n = len(s)
# Giải thích: Số lần gọi đệ quy tối đa là n/2 lần so sánh, tỷ lệ tuyến tính với độ dài chuỗi.

# Thử nghiệm hàm is_palindrome
print(f"'racecar' là palindrome? {is_palindrome('racecar')}") # Kiểm tra chuỗi đối xứng (mong muốn: True)
print(f"'madam' là palindrome? {is_palindrome('madam')}")     # Kiểm tra chuỗi đối xứng (mong muốn: True)
print(f"'hello' là palindrome? {is_palindrome('hello')}")     # Kiểm tra chuỗi không đối xứng (mong muốn: False)
print(f"'abba' là palindrome? {is_palindrome('abba')}")       # Kiểm tra chuỗi đối xứng (mong muốn: True)
print(f"'python' là palindrome? {is_palindrome('python')}")   # Kiểm tra chuỗi không đối xứng (mong muốn: False)


# =================================================================
# BÀI 2: TỐI ƯU FIBONACCI VỚI MEMOIZATION
# =================================================================

print("\n--- BÀI 2: TỐI ƯU FIBONACCI VỚI MEMOIZATION ---") # In tiêu đề Bài 2

# --- Phần A: Fibonacci đệ quy đơn giản ---
def fibonacci_naive(n): # Định nghĩa hàm Fibonacci đệ quy thông thường
    # Base case: F(0) = 0, F(1) = 1
    if n <= 1: # Kiểm tra nếu n nhỏ hơn hoặc bằng 1
        return n # Trả về chính giá trị n đó
    # Recursive case: F(n) = F(n-1) + F(n-2)
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2) # Cộng hai giá trị đệ quy trước đó và trả về
# Độ phức tạp: O(2^n)
# Giải thích: Cây đệ quy phân nhánh nhị phân dẫn đến số bước tính toán tăng theo lũy thừa của 2, cực kỳ chậm.


# --- Phần B: Fibonacci đệ quy tối ưu bằng Memoization ---
def fibonacci_memo(n, memo=None): # Định nghĩa hàm với tham số lưu trữ memo mặc định là None
    # Khởi tạo dictionary cho memo nếu lần đầu tiên gọi hàm chưa truyền vào
    if memo is None: # Kiểm tra xem biến memo có bằng None hay không
        memo = {} # Tạo mới một dictionary trống
    # Kiểm tra xem kết quả F(n) đã tồn tại trong memo hay chưa
    if n in memo: # Nếu n đã là một key trong dictionary memo
        return memo[n] # Trả về kết quả đã được lưu trữ trước đó ngay lập tức
    # Base case: F(0) = 0, F(1) = 1
    if n <= 1: # Kiểm tra điều kiện cơ bản nếu n nhỏ hơn hoặc bằng 1
        memo[n] = n # Lưu giá trị n vào key n của dictionary memo
        return memo[n] # Trả về giá trị đã lưu
    # Recursive case: Tính toán kết quả đệ quy và lưu vào dictionary memo
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo) # Tính F(n-1) + F(n-2) đệ quy, lưu vào memo[n]
    # Trả về kết quả fibonacci của n đã lưu
    return memo[n] # Trả về giá trị của key n trong memo
# Độ phức tạp: O(n) thời gian, O(n) bộ nhớ
# Giải thích: Mỗi trạng thái n chỉ được tính toán duy nhất một lần, các lần sau đều lấy kết quả O(1) từ memo.


# --- Phần C: Fibonacci sử dụng vòng lặp (Iterative) ---
def fibonacci_iterative(n): # Định nghĩa hàm tính Fibonacci bằng vòng lặp thông thường
    # Xử lý trường hợp cơ bản ban đầu: n <= 1
    if n <= 1: # Kiểm tra xem n có nhỏ hơn hoặc bằng 1 không
        return n # Trả về chính n
    # Khởi tạo biến prev lưu F(0) = 0
    prev = 0 # Gán giá trị 0 cho biến prev
    # Khởi tạo biến curr lưu F(1) = 1
    curr = 1 # Gán giá trị 1 cho biến curr
    # Vòng lặp chạy từ 2 đến n để tính lũy tiến lên
    for _ in range(2, n + 1): # Lặp với biến chạy từ 2 đến n
        # Cập nhật: prev nhận giá trị curr, curr nhận giá trị prev + curr
        prev, curr = curr, prev + curr # Gán đồng thời để cập nhật hai số tiếp theo trong dãy
    # Trả về số Fibonacci thứ n đã được tính
    return curr # Trả về kết quả cuối cùng lưu ở biến curr
# Độ phức tạp: O(n) thời gian, O(1) không gian bộ nhớ phụ
# Giải thích: Vòng lặp chạy n-1 lần, chỉ dùng 2 biến lưu trạng thái nên không tốn bộ nhớ phụ.

# Thử nghiệm tính đúng đắn và so sánh thời gian chạy Fibonacci
print("Kiểm tra tính đúng đắn với n = 10:") # In dòng thông báo thử nghiệm
print(f"  Naive F(10)     = {fibonacci_naive(10)}")     # Gọi và in kết quả naive (mong muốn: 55)
print(f"  Memoized F(10)  = {fibonacci_memo(10)}")      # Gọi và in kết quả memo (mong muốn: 55)
print(f"  Iterative F(10) = {fibonacci_iterative(10)}") # Gọi và in kết quả iterative (mong muốn: 55)

print("\n--- So sánh hiệu suất chạy Fibonacci ---") # In tiêu đề so sánh hiệu suất

# Đo thời gian phiên bản Naive (Đệ quy thường) với n = 30
start_naive = time.perf_counter() # Ghi lại thời điểm bắt đầu
res_naive = fibonacci_naive(30) # Thực hiện tính naive với n = 30
time_naive = time.perf_counter() - start_naive # Tính thời gian thực thi (kết thúc trừ bắt đầu)
print(f"Naive F(30) = {res_naive}, Thời gian: {time_naive:.6f}s") # In kết quả và thời gian ra màn hình

# Đo thời gian phiên bản Memoization (Đệ quy có nhớ) với n = 100
start_memo = time.perf_counter() # Ghi lại thời điểm bắt đầu
res_memo = fibonacci_memo(100) # Thực hiện tính memo với n = 100 (đệ quy thường sẽ bị treo máy ở n này)
time_memo = time.perf_counter() - start_memo # Tính thời gian thực thi
print(f"Memo F(100) = {res_memo}, Thời gian: {time_memo:.6f}s") # In kết quả và thời gian ra màn hình

# Đo thời gian phiên bản Iterative (Vòng lặp) với n = 100
start_iter = time.perf_counter() # Ghi lại thời điểm bắt đầu
res_iter = fibonacci_iterative(100) # Thực hiện tính iterative với n = 100
time_iter = time.perf_counter() - start_iter # Tính thời gian thực thi
print(f"Iter F(100) = {res_iter}, Thời gian: {time_iter:.6f}s") # In kết quả và thời gian ra màn hình


# =================================================================
# BÀI 3: CÀI ĐẶT MERGE SORT HOẶC QUICK SORT
# =================================================================

print("\n--- BÀI 3: CÀI ĐẶT THUẬT TOÁN SẮP XẾP ---") # In tiêu đề Bài 3 ra màn hình

# --- Lựa chọn A: Merge Sort (Sắp xếp trộn) ---
def merge_sort(arr): # Định nghĩa hàm merge_sort nhận tham số là mảng arr
    # Base case: Mảng có 1 phần tử hoặc rỗng thì mặc định đã được sắp xếp
    if len(arr) <= 1: # Kiểm tra độ dài mảng có nhỏ hơn hoặc bằng 1 không
        return arr # Trả về chính mảng arr
    # Xác định chỉ số ở giữa mảng để thực hiện chia đôi
    mid = len(arr) // 2 # Chia nguyên độ dài mảng cho 2 để tìm điểm giữa
    # Chia mảng: Lấy nửa bên trái của mảng từ đầu đến mid
    left = arr[:mid] # Cắt lát mảng từ chỉ số 0 đến mid-1
    # Chia mảng: Lấy nửa bên phải của mảng từ mid đến hết
    right = arr[mid:] # Cắt lát mảng từ mid đến hết mảng
    # Conquer: Đệ quy sắp xếp nửa bên trái
    left_sorted = merge_sort(left) # Gọi đệ quy merge_sort cho mảng left
    # Conquer: Đệ quy sắp xếp nửa bên phải
    right_sorted = merge_sort(right) # Gọi đệ quy merge_sort cho mảng right
    # Combine: Trộn hai nửa đã sắp xếp lại thành một mảng hoàn chỉnh
    return merge(left_sorted, right_sorted) # Gọi hàm merge để trộn hai mảng đã sắp xếp và trả về

def merge(left, right): # Định nghĩa hàm trộn hai mảng con đã sắp xếp left và right
    # Khởi tạo danh sách kết quả rỗng
    result = [] # Tạo biến result chứa mảng sau khi trộn
    # Khởi tạo con trỏ i duyệt mảng left
    i = 0 # Gán chỉ số bắt đầu của mảng bên trái bằng 0
    # Khởi tạo con trỏ j duyệt mảng right
    j = 0 # Gán chỉ số bắt đầu của mảng bên phải bằng 0
    # Vòng lặp chạy khi cả hai con trỏ chưa duyệt hết mảng của mình
    while i < len(left) and j < len(right): # Điều kiện: i nhỏ hơn độ dài left và j nhỏ hơn độ dài right
        # So sánh phần tử tại vị trí i của left và vị trí j của right
        if left[i] <= right[j]: # Nếu phần tử mảng trái nhỏ hơn hoặc bằng phần tử mảng phải
            # Thêm phần tử nhỏ hơn vào danh sách kết quả
            result.append(left[i]) # Đưa left[i] vào mảng result
            # Tăng con trỏ i lên 1 đơn vị
            i += 1 # Di chuyển con trỏ sang phần tử tiếp theo ở mảng trái
        # Ngược lại nếu phần tử mảng phải nhỏ hơn
        else: # Trường hợp ngược lại (right[j] < left[i])
            # Thêm phần tử nhỏ hơn vào danh sách kết quả
            result.append(right[j]) # Đưa right[j] vào mảng result
            # Tăng con trỏ j lên 1 đơn vị
            j += 1 # Di chuyển con trỏ sang phần tử tiếp theo ở mảng phải
    # Thêm các phần tử còn dư của mảng left vào sau kết quả (nếu có)
    result.extend(left[i:]) # Nối phần mảng left từ chỉ số i đến hết vào result
    # Thêm các phần tử còn dư của mảng right vào sau kết quả (nếu có)
    result.extend(right[j:]) # Nối phần mảng right từ chỉ số j đến hết vào result
    # Trả về kết quả trộn hoàn chỉnh
    return result # Trả về mảng result đã được trộn và sắp xếp
# Độ phức tạp: O(n log n)
# Giải thích: Mảng được chia đôi log(n) lần (chiều sâu cây đệ quy), và ở mỗi tầng ta mất O(n) bước để trộn lại.


# --- Lựa chọn B: Quick Sort (Sắp xếp nhanh) ---
def quick_sort(arr): # Định nghĩa hàm quick_sort nhận tham số mảng arr
    # Base case: Mảng có từ 1 phần tử trở xuống mặc định đã được sắp xếp
    if len(arr) <= 1: # Kiểm tra độ dài mảng có nhỏ hơn hoặc bằng 1 không
        return arr # Trả về chính mảng arr
    # Chọn phần tử chốt (pivot) là phần tử ở vị trí giữa mảng
    pivot = arr[len(arr) // 2] # Lấy giá trị của phần tử nằm ở giữa mảng
    # Partition: Lọc ra các phần tử nhỏ hơn pivot bằng list comprehension
    left = [x for x in arr if x < pivot] # Tạo mảng chứa các phần tử nhỏ hơn pivot
    # Partition: Lọc ra các phần tử bằng pivot
    middle = [x for x in arr if x == pivot] # Tạo mảng chứa các phần tử bằng pivot
    # Partition: Lọc ra các phần tử lớn hơn pivot
    right = [x for x in arr if x > pivot] # Tạo mảng chứa các phần tử lớn hơn pivot
    # Gọi đệ quy sắp xếp phần bên trái, bên phải và nối kết hợp chúng lại
    return quick_sort(left) + middle + quick_sort(right) # Trả về kết quả sau khi ghép nối các phần
# Độ phức tạp trung bình: O(n log n)
# Giải thích: Chọn chốt tốt chia mảng thành các phần tương đương, quá trình đệ quy chia thành log(n) tầng, mỗi tầng duyệt O(n).

# Kiểm tra tính đúng đắn của Merge Sort và Quick Sort
arr_test = [64, 34, 25, 12, 22, 11, 90] # Khai báo mảng thử nghiệm ban đầu
print(f"Mảng ban đầu: {arr_test}") # In mảng ban đầu
print(f"Kết quả Merge Sort: {merge_sort(arr_test)}") # In kết quả sắp xếp bằng Merge Sort
print(f"Kết quả Quick Sort: {quick_sort(arr_test)}") # In kết quả sắp xếp bằng Quick Sort


# --- Phần nâng cao: Đo thời gian thực thi với mảng lớn và so sánh với Python sorted() ---
print("\n--- Phần nâng cao: Đo thời gian thực thi thuật toán sắp xếp ---") # In tiêu đề

# Sinh các mảng ngẫu nhiên để làm dữ liệu kiểm thử
arr_small = [random.randint(1, 1000) for _ in range(100)] # Sinh mảng nhỏ chứa 100 số ngẫu nhiên từ 1 đến 1000
arr_large = [random.randint(1, 10000) for _ in range(5000)] # Sinh mảng lớn chứa 5000 số ngẫu nhiên từ 1 đến 10000

# Đo thời gian sắp xếp mảng nhỏ (100 phần tử) bằng Quick Sort
start_small = time.perf_counter() # Ghi nhận thời điểm bắt đầu
sorted_small = quick_sort(arr_small.copy()) # Sắp xếp bản sao của mảng nhỏ để tránh thay đổi mảng gốc
time_small = time.perf_counter() - start_small # Tính thời gian chạy
print(f"Thời gian Quick Sort sắp xếp 100 phần tử: {time_small:.6f}s") # In thời gian đo được

# Đo thời gian sắp xếp mảng lớn (5000 phần tử) bằng Quick Sort
start_large_quick = time.perf_counter() # Ghi nhận thời điểm bắt đầu
sorted_large_quick = quick_sort(arr_large.copy()) # Sắp xếp bản sao của mảng lớn
time_large_quick = time.perf_counter() - start_large_quick # Tính thời gian chạy
print(f"Thời gian Quick Sort sắp xếp 5000 phần tử: {time_large_quick:.6f}s") # In thời gian đo được

# Đo thời gian sắp xếp mảng lớn (5000 phần tử) bằng Merge Sort
start_large_merge = time.perf_counter() # Ghi nhận thời điểm bắt đầu
sorted_large_merge = merge_sort(arr_large.copy()) # Sắp xếp bản sao của mảng lớn bằng Merge Sort
time_large_merge = time.perf_counter() - start_large_merge # Tính thời gian chạy
print(f"Thời gian Merge Sort sắp xếp 5000 phần tử: {time_large_merge:.6f}s") # In thời gian đo được

# Đo thời gian sắp xếp mảng lớn (5000 phần tử) bằng thuật toán sorted() có sẵn của Python
start_builtin = time.perf_counter() # Ghi nhận thời điểm bắt đầu
sorted_builtin = sorted(arr_large) # Sắp xếp mảng lớn bằng hàm build-in sorted()
time_builtin = time.perf_counter() - start_builtin # Tính thời gian chạy
print(f"Thời gian Python built-in sorted(): {time_builtin:.6f}s") # In thời gian đo được
