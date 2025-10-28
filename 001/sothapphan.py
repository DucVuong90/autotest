#Nhập một số bất kỳ ở hệ thập phân
print("Vui lòng nhập một số bất kỳ ở hệ thập phân: ")
value = input()
isParseDone = False

try:
    sothapphan = int(value)
    isParseDone = True
except:
    print("Invalid input. Please try again") 

if isParseDone:
    print("Số thập phân %d trong hệ bát phân là %o" % (sothapphan, sothapphan))

