class IRCTCticket:
    def __init__(self,pass_name,age,Train_no,seat_class,fare):
        self.pass_name=pass_name
        self.age=age
        self.Train_no=Train_no
        self.seat_class=seat_class
        self.fare=fare
        
    def disply_ticket(self):
        print("IRCTC TRAIN TICKET")
        print(f"passenger name: {self.pass_name}")
        print(f"age : {self.age}")
        print(f"Train no: {self.Train_no}")
        print(f"seat_class: {self.seat_class}")
        print(f"fare: {self.fare:,.2f}")
        
    @staticmethod
    def validate_train_number(Train_no):
        return str(Train_no).isdigit and len(str(Train_no))==5
        

train_num="1234"
if IRCTCticket.validate_train_number(train_num):
    booking=IRCTCticket("vinoth",23,234,2344)
    booking.validate_train_number()
    
else:
    "train number is invalid"
    

ticket=IRCTCticket("vinoth",23,1234,"AC",2344)
ticket.disply_ticket()