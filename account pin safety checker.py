class Account:
    def __init__(self, owner, pin):
        self.owner = owner
        self.__pin = None               
        self.set_pin(pin)

    def set_pin(self, pin):
        if len(pin) == 4 and pin.isdigit() and len(set(pin)) > 1 and pin != "1234":
            self.__pin = pin
            print("PIN saved.")
        else:
            print("Unsafe PIN rejected.")

    def __str__(self):
        return f"Owner: {self.owner}, PIN: ****"

acc = Account("Asha", "4821")
acc.__pin = "0000"                      
print(acc._Account__pin)                
acc.set_pin("1111")                     
print(acc)                              