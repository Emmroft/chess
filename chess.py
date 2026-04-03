quit = 0
boards = [
    ['R','N','B','K','Q','B','N','R'],
    ['P','P','P','P','P','P','P','P'],
    ['0','0','0','0','0','0','0','0'],
    ['0','0','0','0','0','0','0','0'],
    ['0','0','0','0','0','0','0','0'],
    ['0','0','0','0','0','0','0','0'],
    ['p','p','p','p','p','p','p','p'],
    ['r','n','b','k','q','b','n','r']
    ]
boardict = {'R':'Ｒ','N':'Ｎ','B':'Ｂ','K':'Ｋ','Q':'Ｑ','P':'Ｐ',
            '0':'　','r':'ｒ','n':'ｎ','b':'ｂ','k':'ｋ','q':'ｑ','p':'ｐ',
            1:'１',2:'２',3:'３',4:'４',5:'５',6:'６',7:'７',8:'８'}
turn = 'lower'
rounds = 1
while quit != 'q':
    print('　　ａｂｃｄｅｆｇｈ　　')
    print('　　｜｜｜｜｜｜｜｜　　',end='')
    for i in range(0,8):
        print('')
        print(boardict[i+1], '—', sep='', end='')
        for j in  range(0,8):
            print(boardict[boards[i][j]], end='')
        print('—', boardict[i+1], sep='', end='')
    print('')
    print('　　｜｜｜｜｜｜｜｜　　')
    print('　　ａｂｃｄｅｆｇｈ　　')
    print('')
    print('回合数：', rounds, '\t', sep='', end='')
    if (turn == 'lower'):
        print('小写执棋')
    else:
        print('大写执棋')
    codnat = input('输入坐标：')
    quit = input()
