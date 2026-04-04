def Rr(x1,y1,x2,y2):
    if ((x1 == x2) or (y1 == y2)):
        return True
    else:
        return False

def Nn(x1,y1,x2,y2):
    i = x2 - x1
    j = y2 -y1
    if ((i == 2) or (i == -2)):
        if ((j == 1) or (j == -1)):
            return True
        else:
            return False
    elif ((i == 1) or (i == -1)):
        if ((j == 2) or (j == -2)):
            return True
        else:
            return False
    else:
        return False

def Bb(x1,y1,x2,y2):
    return True

def Kk(x1,y1,x2,y2):
    i = x2 - x1
    j = y2 - y1
    if i == 0:
        if ((j == -1) or (j == 1)):
            return True
        else:
            return False
    elif ((i == 1) or (i == -1)):
        if (-1 <= j <= 1):
            return True
        else:
            return False
    else:
        return False

def Qq(x1,y1,x2,y2):
    return True

def Pp(x1,y1,x2,y2):
    i = x2 - x1
    if (turn == 'lower'):   
        if i == -1:
            return True
        else:
            return False
    else:
        if i == 1:
            return True
        else:
            return False

quit = 0
while (quit != 'q'):
    quit = input('开始新一局/q退出：')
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
    turn = None
    turns = 0
    rounds = 1
    finish = 0
    cona1 = (4,4)
    cona2 = (4,4)

    while (finish == 0):
        kingstat = boards[cona2[0]][cona2[1]]
        boards[cona2[0]][cona2[1]] = boards[cona1[0]][cona1[1]]
        boards[cona1[0]][cona1[1]] = '0'

        print()
        print('————————————')
        print('　　ａｂｃｄｅｆｇｈ　　')
        print('　　｜｜｜｜｜｜｜｜　　',end='')
        for i in range(0,8):
            print('')
            print(boardict[9 - i - 1], '—', sep='', end='')
            for j in  range(0,8):
                print(boardict[boards[i][j]], end='')
            print('—', boardict[9 - i - 1], sep='', end='')
        print('')
        print('　　｜｜｜｜｜｜｜｜　　')
        print('　　ａｂｃｄｅｆｇｈ　　')
        print('')
        print('目前回合：', rounds, '\t', sep='', end='')
        turns += 1
        if (turns%2 == 0):
            rounds += 1

        if ((kingstat == 'k') or (kingstat == 'K')):
            finish = 1
            if (turn == 'lower'):
                print('小写胜出!')
                print('————————————')
                print('—ＧＡＭＥ——ＯＶＥＲ—')
                print('————————————')
                print()
                break
            else:
                print('大写胜出!')
                print('————————————')
                print('—ＧＡＭＥ——ＯＶＥＲ—')
                print('————————————')
                print()
                break

        if (turn == 'lower'):
            turn = 'upper'
        else:
            turn = 'lower'

        if (turn == 'lower'):
            print('小写执棋')
        else:
            print('大写执棋')

        invalid = 1
        while (invalid == 1):
            conain1 = input('输入棋子坐标：')
            if len(conain1) == 2:
                if (97 <= ord(conain1[0]) <= 104):
                    if (49 <= ord(conain1[1]) <= 56):
                        a = 7 - ord(conain1[1]) + 49
                        b = ord(conain1[0]) - 97
                        cona1 = (a,b)
                        if (turn == 'lower'):
                            if (97 <= ord(boards[cona1[0]][cona1[1]]) <= 122):
                                invalid = 0
                            else:
                                print('\t输入无效')
                        else:
                            if (65 <= ord(boards[cona1[0]][cona1[1]]) <= 90):
                                invalid = 0
                            else:
                                print('\t输入无效')
                    else:
                        print('\t输入无效')
                else:
                    print('\t输入无效')
            else:
                print('\t输入无效')

        invalid = 1
        while (invalid == 1):
            conain2 = input('输入落子坐标：')
            if len(conain1) == 2:
                if (97 <= ord(conain2[0]) <= 104):
                    if (49 <= ord(conain2[1]) <= 56):
                        a = 7 - ord(conain2[1]) + 49
                        b = ord(conain2[0]) - 97
                        cona2 = (a,b)
                        if (turn == 'lower'):
                            if (ord(boards[a][b]) < 97):
                                match boards[cona1[0]][cona1[1]]:
                                    case 'r':
                                        if Rr(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'n':
                                        if Nn(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'b':
                                        if Bb(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'k':
                                        if Kk(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'q':
                                        if Qq(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'p':
                                        if Pp(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                            else:
                                print('\t输入无效')
                        else:
                            if ((ord(boards[a][b]) < 65) or (ord(boards[a][b]) > 90)):
                                match boards[cona1[0]][cona1[1]]:
                                    case 'R':
                                        if Rr(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'N':
                                        if Nn(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'B':
                                        if Bb(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'K':
                                        if Kk(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'Q':
                                        if Qq(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                                    case 'P':
                                        if Pp(cona1[0],cona1[1],cona2[0],cona2[1]):
                                            invalid = 0
                                        else:
                                            print('\t输入无效')
                            else:
                                print('\t输入无效')
                    else:
                        print('\t输入无效')
                else:
                    print('\t输入无效')
            else:
                print('\t输入无效')

