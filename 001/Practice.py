
Heroes = "Iron Man"
Juniors = "Man"


#Lấy character từ 1 đến 5 bỏ 6
Index = Heroes[1:6]
print(Index)

#Lấy character từ 0 đến ký tự cuối cùng
Index2 = Heroes[0:len(Heroes)]
print(Index2)

#Kiểm tra một chuỗi B có ký tự thuộc chuỗi A hay không
Legacies = Juniors in Heroes
print(Legacies)

#Ép biến chuỗi thành số
Character = int("72") + 5
print(Character)

#Ép biến số thành chuỗi
Number = str(72) + "5"
print(Number)