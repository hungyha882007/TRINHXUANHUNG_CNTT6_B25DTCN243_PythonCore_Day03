# ==========================================
# 1. DỮ LIỆU ĐẦU VÀO THỰC TẾ
# ==========================================
inventory = [ 
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"}, 
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"}, 
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"}, 
    {"id": "SP4", "ten": "Màn hình Dell 27 inch", "gia": 4500000, "danh_muc": "Thiết bị"}, 
    {"id": "SP5", "ten": "Sạc dự phòng 20000mAh", "gia": 350000, "danh_muc": "Phụ kiện"} 
] 

students = [ 
    {"name": "An", "gpa": 7.2}, 
    {"name": "Bình", "gpa": 9.5}, 
    {"name": "Cường", "gpa": 6.8}, 
    {"name": "Dũng", "gpa": 8.4} 
] 


# ==========================================
# BÀI 1: LINEAR SEARCH LỌC SẢN PHẨM
# ==========================================
def linear_search_filter(cart, target_category, max_price):
    result = []
    # Duyệt tuyến tính qua từng sản phẩm
    for sp in cart:
        # Kiểm tra điều kiện: Giá <= max_price VÀ Đúng danh mục
        if sp["gia"] <= max_price and sp["danh_muc"] == target_category:
            result.append(sp)
    return result

# Chạy thử Bài 1
target_category = "Phụ kiện"
max_price = 1000000

ket_qua_loc = linear_search_filter(inventory, target_category, max_price)

print("KẾT QUẢ LỌC SẢN PHẨM (LINEAR SEARCH MULTI-CRITERIA)")
print(f"Danh mục tìm kiếm: {target_category} | Giá tối đa: {max_price:,} VNĐ")
print(f"Tìm thấy {len(ket_qua_loc)} sản phẩm phù hợp:")
for sp in ket_qua_loc:
    print(f"  -> [{sp['id']}] {sp['ten']} | Giá: {sp['gia']:,} VNĐ")


# ==========================================
# BÀI 2: BUBBLE SORT SẮP XẾP GPA GIẢM DẦN
# ==========================================
def bubble_sort_students(arr):
    n = len(arr)
    # Vòng lặp ngoài cho số lượt duyệt
    for i in range(n):
        swapped = False  # Cờ tối ưu thuật toán (dừng sớm)
        
        # Vòng lặp trong so sánh các phần tử liền kề
        for j in range(0, n - i - 1):
            # Do cần giảm dần, nếu phần tử đứng trước nhỏ hơn phần tử đứng sau thì đổi chỗ
            if arr[j]["gpa"] < arr[j + 1]["gpa"]:
                # Pythonic Swap (Đổi chỗ trực tiếp)
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                
        # Nếu không có sự thay đổi nào trong lượt duyệt, mảng đã sắp xếp xong
        if not swapped:
            break
            
    return arr

# Chạy thử Bài 2
danh_sach_xap_xep = bubble_sort_students(students)

print("\nBẢNG XẾP HẠNG SINH VIÊN (BUBBLE SORT - GPA GIẢM DẦN)")
for index, sv in enumerate(danh_sach_xap_xep, start=1):
    print(f"Top {index}: {sv['name']} - {sv['gpa']} điểm")