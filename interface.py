
print("___________________________________________")
print("\t\t இந்திய அரசு வைப்பகம்")
print("\t\t\t BANK OF INDIA")
print("___________________________________________")
print("\t\tதானியங்கி சேவைகள்")
print("\t\t\tATM SERVICES")
print("___________________________________________")
user_id=int(input("தங்களின் பயனர் நுழைவு எண்ணை உள்ளிடவும்\nEnter you User ID :"))
passkey=int(input("தங்களின் கடவுச்சொல்லை உள்ளிடவும்\nEnter your Password :"))
if(user_id==33 and passkey==6382):
	print("_______________________________")
	print("பயனர் பெயர் : சந்திரசேகரன்\nUSER NAME : CHANDRASEKARAN S\nகணக்கு எண் : 179238\nACCOUNT NUMBER : 179238")
	print("_______________________________")
	balance=5000
	mid=300
	while(True):
		print("தாங்கள் விரும்பும் சேவையைத் தேர்ந்தெடுக்கவும் \n1.இருப்புத்தொகை சரிபார்ப்பு \n2.வைப்பு\n 3.திரும்பப் பெறுதல் \n4.பணப் பரிமாற்றம் \n5.வெளியேறு")
		print("\n")
		print("Choose you Service\n1.Balance Check\n2.Deposit\n3.Withdrawal\n4.Money Transfer\n5.Quit")
		choice=int(input("Enter your Service:"))
		if(choice==1):
			print("இருப்புத் தொகை:\nAccount Balance : ",balance)
			print("______________________________________")
		elif(choice==2):
			amt=int(input("தொகை(எண்களில்):\nEnter the Amount:"))
			balance+=amt
			print("தொகை இருப்பு வெற்றிகரமாக இருப்பு வைக்கப்பட்டது\nAmount Deposited Successfully")
			print("இருப்புத் தொகை:\nAccount Balance :",balance)
			print("______________________________________")
		elif(choice==3):
			amt=int(input("தொகை(எண்களில்):\nEnter the Amount:"))
			if(amt>balance):
				print("போதிய இருப்புத்தொகை இல்லை\nNot Enough Balance !")
			else:
				balance-=amt
				print("தொகை வெற்றிகரமாக திரும்பப் பெறப்பட்டது\nAmount Withdrawn Successfully")
				print("இருப்புத்தொகை:\nAccount Balance :",balance)
			print("______________________________________")
		elif(choice==4):
			mid=int(input("வைப்பகக் கணக்கு எண்ணை உள்ளிடவும்\nEnter the BANK ID number :"))
			amt=int(input("தொகை(எண்களில்):\nEnter your Amount:"))
			mid+=amt
			balance-=amt
			print("தொகை வெற்றிகரமாக அனுப்பப்பட்டது\nMoney Transferred Successfully")
			print("இருப்புத்தொகை:\nAccount Balance :",balance)
			print("______________________________________")
		elif(choice==5):
			print("தங்கள் வருகைக்கு மிக்க நன்றி ! மீண்டும் வருக !!!")
			print("______________________________________")
			print("நுண்ணிய நூல்பல கற்பினும் மற்றும்தன்\nஉண்மை அறிவே மிகும்\n\t\t\t\t\t-திருவள்ளுவர்")
			print("______________________________________")
			break
		else:
			print("தவறான உள்ளீடு அளிக்கப்பட்டுள்ளது\nInvalid Choice")
else:
	print("பயனர் தகவல்கள் கிடைக்கப் பெறவில்லை\nNo user Details Found")
