# thông tin sản phảm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# lấy sản phẩm sửa từ 0 thành 1 
product_code = product_info[0]

# lấy tên sản phẩm từ 2 thành 1
product_name = product_info[1]

# đếm số lượng sản phẩm -> sử dụng len
product_len = len(product_info)

# cập nhật giá bán bằng tuplee mới 
# sử dụng từ idx 0 -> 2 rồi côg với giá trị mới
product_info = product_info[:3] + (279000,) 

# hiển thị
print('Mã sản phẩm: ', product_name)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_len)
print("Thông tin sản phẩm sau cập nhật:", product_info)