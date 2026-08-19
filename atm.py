
ICIC_Santhi={'name':'Santhi',
             'addhar':'454323456',
             'Pan':'3er345678g',
             'ATM_PIN':'2020',
             'Balance':5000,
             'Transaction History':[]}
remain_A=3
withdraw=0
deposite=0
import random
from datetime import datetime
import sys
now=datetime.now()
while remain_A>0:
        pin_=input('Enter your atm pin: ')
        if len(pin_)==4:
                if pin_ in ICIC_Santhi['ATM_PIN']:
                        otp=random.randint(1000,9999)
                        print(otp)
                        user_otp=int(input('Please Enter your otp: '))
                        if user_otp==otp:
                            print('---Welcome to the ATM---')

                            opt_=int(input('Enter \n1.Withdraw \n2.Deposite \n3.Check Balance \n4.Transaction History \n5.Pin change \n6.Exit: \n'))
                            if opt_==1:
                                withdraw_m=int(input('Enter the amount you want to withdraw: '))
                                if withdraw_m<=ICIC_Santhi['Balance'] and withdraw_m%100==0:
                                        ICIC_Santhi['Balance']-=withdraw_m
                                        withdraw=withdraw_m
                                        print(f'You have withdraw {withdraw_m} and the total balance: {ICIC_Santhi['Balance']}, {now.strftime('%H:%M %y-%m-%d')}')
                                        user_=int(input('Enter  \n1.Homepage \n2.Exit: \n'))
                                        if user_==1:
                                                print('Home page')
                                        else:
                                                print('Thank you for visiting')
                                                break
                                else:
                                        print('Can not provide change or no balance')
                                        break
                            elif opt_==2:
                                deposite_m=int(input('Enter the money you want to deposite: '))
                                if deposite_m%100==0:
                                        ICIC_Santhi['Balance']+=deposite_m
                                        print(f' You have deposite {deposite_m} and the total balance: {ICIC_Santhi['Balance']}, {now.strftime('%H:%M %y-%m-%d')}')
                                        deposite=deposite_m
                                        user_=int(input('Enter  \n1.Homepage \n2.Exit: \n'))
                                        if user_==1:
                                                print('Home page')
                                        else:
                                                print('Thank you for visiting')
                                                break
                                else:
                                        print('Change can not be deposite')
                                        break
                            elif opt_==3:
                                print(f'Your total available Balance: {ICIC_Santhi['Balance']}, {now.strftime('%H:%M %y-%m-%d')}')
                                user_=int(input('Enter  \n1.Homepage \n2.Exit: \n'))
                                if user_==1:
                                        print('Home page')
                                else:
                                        print('Thank you for visiting')
                                        break
                                
                            elif opt_==4:
                                print(f'Transaction history: withdraw amount:{withdraw}, deposite amout:{deposite}, {now.strftime('%H:%M %y-%m-%d')}')
                                
                                user_=int(input('Enter  \n1.Homepage \n2.Exit: \n'))
                                if user_==1:
                                        print('Home page')
                                else:
                                        print('Thank you for visiting')
                                        break
                                
                            elif opt_==5:
                                pin_c=input('Enter old pin: ')
                                if pin_c==ICIC_Santhi['ATM_PIN']:
                                        new_pin=input('Enter a new 4 digit ATM pin: ')
                                        if len(new_pin)==4:
                                                print(f'your ATM Pin is changed successfully at {now.strftime('%H:%M %y-%m-%d')}')
                                                ICIC_Santhi['ATM_PIN']=new_pin
                                        else:
                                                print('Please Enter a 4 digit pin')
                                else:
                                        print('Incorrect Pin, Please enter correct pin')
                                user_=int(input('Enter  \n1.Homepage \n2.Exit: \n'))
                                if user_==1:
                                        print('Home page')
                                else:
                                        print('Thank you for visiting')
                                        break
                            elif opt_==6:
                                     print('Thank you for visiting')
                                     sys.exit()
                                
                        else:
                                print('Invalid otp, Please enter correct otp')
                                
                else:
                    remain_A-=1
                    if remain_A>0:
                        print(f'Incorrect pin and you have only {remain_A}')
                    else:
                        print('Your card is blocked')
                        break
        else:
                print('Please enter only 4 digit atm pin')
        
                
