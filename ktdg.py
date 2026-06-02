# Câu 1:
price = int(input("Nhập vào đơn giá của sản phẩm: "))
quantity = int(input("Nhập vào số lượng mua: "))
total = price * quantity
if total >= 1000000 :
    discount = total * 10 / 100
    total = total - discount
print(f"Số tiền quý khách phải thanh toán là: {total}")

# Câu 2: 
cur_password = "123456"
count = 0
while True:
    password= input("Nhập mật khẩu: ")
    if (password == cur_password):
        print("Đăng nhập thành công")
        break
    else:
        count += 1
        if count == 3:
            print("Tài khoản đã bị khóa")
            break
        else:
            print("Mật khẩu sai. Yêu cầu nhập lại")

# Câu 3:        
total_product = 0
valid_container = 0
count = 1

while True:
    product_amount = int(input(f"Nhập số lượng sản phẩm của thùng hàng {count}: "))
    if product_amount < 0 :
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif product_amount == 0 :
        print("Kết thúc")
        break
    else:
        total_product += product_amount
        valid_container += 1
        count += 1
print(f"Tổng số thùng hàng đã đếm được: {valid_container}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}")
 