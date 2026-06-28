class chatbot():
    def __init__(self):
        self.username = ""
        self.password = ""
        self.loggedin = False
        self.menu()
        
    def menu(self):
        user_input = input("""Welcome to chatbot!!what help you need today?
                           1. Press 1 to signup
                           2. Press 2 to signin
                           3. Press 3 to write a post on our channel
                           4. Press 4 to message a friend
                           5. Press any other key to exit chatbot.\n ---> """)
        if user_input == "1":
            self.signup()
        elif user_input == "2":
            self.signin()
        elif user_input == "3":
            self.my_post()
        elif user_input == "4":
            self.sendmsg()
        else:
            exit() 
            
    def signup(self):
        email = input("enter your email here --> ")
        pwd = input("enter your password --> ")
        self.username = email
        self.password = pwd
        print("you have signdup successfully ")
        print("/n")
        self.menu()
        
    def signin(self):
        if self.username =='' and self.password == '':
            print("please signup first by pressing 1 in the menu!!")
        else:
            uname= input("enter your email --> ")
            pwd = input("enter your pwd --> ")
            if self.username==uname and self.password==pwd:
                print("you have signed in successfully!!")
                self.loggedin = True
            else:
                print("please enter correct credentials!!")
        print("/n")
        self.menu() 
        
    def my_post(self):
        if self.loggedin==True:
            txt = input("Enter your message here!!!")
            print(f"Following content has been posted -->{txt}")
        else:
            print("Please signin first to write a post here!!!")
        print("/n")
        self.menu()
        
    def sendmsg(self):
        if self.loggedin==True:
            msg = input("Whom you want to send msg too?")
            print(f"Your msg is send to {msg}")
        else:
            print("Please signin first to send a msg!!!")
        print("/n")
        self.menu()
            
            
obj = chatbot()