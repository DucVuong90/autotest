# Nếu blank thì lấy giá trị default từ trái qua phải

c = ' a : {}, b : {}'.format(1,2)
print(c)

# Nếu không blank lấy theo số thứ tự của order lập trình (chỉ mục index)

d = ' a : {2}, b : {0}, c : {1} '.format(3,2,1)
print(d)


# Đặt biến trong chuỗi

r = 'a :{one}, b : {two}'.format( one = 111, two = 222)
print(r)


# Căn giữa ký tự trong chuỗi
a = 'Shadow {:*^50} Fiend'.format('Magic')
print(a)


b = 'Shadow {:*^50} Shaman'.format('Chicken')
print(b)