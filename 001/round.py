try:
# Nhập số thập phân A
    print("Nhập số thập phân A")
    a = float(input())
# Nhập số lượng chữ số sẽ làm tròn
    print("Nhập số lượng chữ số sẽ làm tròn")
    b = int(input())

    formatedNum = round(a,b)

    print('Số làm tròn sẽ là:', formatedNum)

    print('Số làm tròn qua cấu trúc format: {0:.{1}f}'.format(a,b))

except:
    print('Giá trị đầu vào không hợp lệ!')   