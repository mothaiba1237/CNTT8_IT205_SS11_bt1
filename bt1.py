# (1) PHÂN TÍCH LỖI

# product_info có 4 phần tử.
# "SP001" ở index 0, nên product_info[1] lấy sai mã sản phẩm.
# "Áo polo nam" ở index 1, nên product_info[2] lấy sai tên sản phẩm.
# product_info.length() lỗi vì tuple không có hàm length().
# Muốn đếm số phần tử dùng len().
# product_info[3] = 279000 không hợp lệ vì tuple không cho phép sửa trực tiếp.
# Muốn cập nhật giá bán phải tạo tuple mới.


# (2) SỬA LỖI

product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]

product_name = product_info[1]

product_length = len(product_info)

updated_product_info = (
    product_info[0],
    product_info[1],
    product_info[2],
    279000
)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", updated_product_info)