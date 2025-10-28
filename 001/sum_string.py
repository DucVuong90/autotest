#Nhập vào dãy các số cách nhau bởi khoảng trắng
print('Nhập vào dãy các số cách nhau bởi khoảng trắng')
valueA = input()
AList = valueA.split()
try:
    NumberList = map(int,AList)
    TotalNumber = sum(NumberList)
    print ('Tổng dãy số nguyên bất kỳ là :',TotalNumber)
except:
    print('Giá trị đầu vào không hợp lệ')    
