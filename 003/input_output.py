with open ('D:/Automation/Python/HomeWork/003/input.inp','r', encoding='utf-8') as fileInp:
    gosu = fileInp.readlines().rstrip('\n')
with open ('output.out', 'wb') as fileOutp:
    legend = 'Ai là GOAT trong giới Dota 2 ? Đó là {}'   
    fileOutp.write(legend.encode('utf-8'))