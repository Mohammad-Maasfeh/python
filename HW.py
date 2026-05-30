MENU='please select one of the following:\n1- Open a new account\n2- Deposit\n3- Withdraw\n4- Inquiry\n5- Exit'

list_Accounts=[]
list_Transactions=[]

try:
    f=open('Accounts.txt','r')
    for line in f:
        line=line.rstrip('\n')
        data=line.split(',') 
        list_Accounts.append(data)
        
    file=open('Transactions.txt','r')
    for l in file:
        l=l.rstrip('\n')
        data=l.split(',')
        list_Transactions.append(data)
except Exception:
    f=open('Accounts.txt','w')
    f.write('1251,Sara Khaled,71144444\n456,Ahmwd Ali,61111111\n9873,Nasser Mohammed,62345412\n555,Kaled Yaseen,7777777\n')
    f.close()
    file=open('Transactions.txt','w')
    file.write('1251,d,5000\n1251,w,340\n9873,d,7500\n1251,w,2000\n1251,d,550\n9873,d,400\n')
    file.close()
    f=open('Accounts.txt','r')
    for line in f:
        line=line.rstrip('\n')
        data=line.split(',') 
        list_Accounts.append(data)

    file=open('Transactions.txt','r')
    for l in file:
        l=l.rstrip('\n')
        data=l.split(',')
        list_Transactions.append(data)

finally:
    f.close()
    file.close()



def open_new_acc():
    try:
        accNo=int(input('Enter account No.: '))
        for x in list_Accounts:
            if accNo==int(x[0]):
                print('This number is already in the system')
                choice()
        else:
            new_name=input('Enter customer name: ')
            mobile=int(input('Enter customer mobile: '))
            result=[]
            result.append(accNo)
            result.append(new_name)
            result.append(mobile)
            list_Accounts.append(result)
            choice()
    except Exception as err:
        print(type(err))



def deposit():
    try:
        accNo=int(input('Enter account No.: '))
        for x in list_Accounts:
            if accNo==int(x[0]):
                deposit=int(input('Enter the amount to be deposited: '))
                result=[]
                result.append(str(accNo))
                result.append('d')
                result.append(str(deposit))
                list_Transactions.append(result)
                choice()
                
                
        print("There is no account with this number")
        choice()
    except Exception as err:
        print(type(err))


def withdraw():
    try:
        accNo=int(input('Enter account No.: '))
    
        deposit=0
        withdrawn=0
        balance=0
        for i in list_Transactions:
            if i[1]=='d' and str(accNo)==i[0]:
                deposit+=float(i[2])
                
            if i[1]=='w' and str(accNo)==i[0]:
                withdrawn+=float(i[2])
        balance=deposit-withdrawn
        
        for x in list_Accounts:
            if int(accNo)==int(x[0]):
                withdraw=int(input('Enter the amount to be withdrawn: '))
                if withdraw>balance:
                    print('No sufficient fund')
                    choice()
                    break 
                else:
                    if withdraw<=balance:
                        result=[]
                        result.append(accNo)
                        result.append('w')
                        result.append(withdraw)
                        list_Transactions.append(result)
                        choice()
        else:

            print("There is no account with this number")
            choice()
    except Exception as err:
        print(type(err))
    



def inquiry():
    try:
        accNo=int(input("Enter account No.: "))
        withraw=0
        deposite=0
        balance=0
        for x in list_Accounts:
            if accNo==int(x[0]):
                name=x[1]
                mobile=x[2]
                for i in list_Transactions:
                    if str(accNo)==i[0] and i[1]=='d':
                            deposite+=float(i[2])
                for i in list_Transactions:
                    if str(accNo)==i[0] and i[1]=='w':
                            withraw+=float(i[2])
                balance=deposite-withraw

                print(f'Name: {name}')
                print(f'Mobile: {mobile}')
                print(f'balance: {balance}')      
                choice()
        print('There is no account with this number')
        choice()
    except Exception as err:
        print(type(err))
        
                
def Exit():
    try:
        ACC=open('Accounts.txt','w')
        for x in list_Accounts:
            for i in range(len(x)):
                if i == len(x) - 1:
                    ACC.write(f'{x[i]}\n')

                else:
                    ACC.write(f'{x[i]},')
        TRA=open('Transactions.txt','w')
        for y in list_Transactions:
            for i in range(len(y)):
                if i ==len(y)-1:
                    TRA.write(f'{y[i]}\n')

                else:
                    TRA.write(f'{y[i]},')
    except Exception as err:
        print(type(err))
    finally:
        ACC.close()
        TRA.close() 
    

def choice():
    try:
        print(MENU)
        choice=int(input('Your choice: '))
        if choice==1:
            open_new_acc()
            exit(0)
        if choice==2:
            deposit()
            exit(0)
        if choice==3:
            withdraw()
            exit(0)
        if choice==4:
            inquiry()
            exit(0)
        if choice==5:
            Exit()
            exit(0)
        else:
            exit(0)
    except Exception as err:
        print(type(err))



def main():
    choice()
main()