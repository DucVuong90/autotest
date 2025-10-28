try:
    with open ('D:/Automation/Python/HomeWork/002/input.inp', 'r' , encoding = 'utf-8') as fileInp:
        ten = fileInp.readline().rstrip('\n')
        tuoi = int(fileInp.readline().rstrip('\n'))
            
    with open ('output.out', 'wb') as fileOut:
        StringTiengViet = ' 15 năm nữa, tuổi của {} sẽ là {}'. format(ten, tuoi + 15)
        fileOut.write(StringTiengViet.encode('utf8'))
except FileNotFoundError:
    print ('Không tìm thấy file')       
except:
    print ('Định dạng file không hợp lệ')
