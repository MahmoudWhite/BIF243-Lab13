class Garage:
    def __init__(self,name,cars):
        self.name=name
        self.__cars=cars
        self.__open=False
        self.__moves=0
    def get_cars(self):
        return self.__cars
    def get_moves(self):
        return self.__moves
    def is_open(self):
        return self.__open
    def open_door(self):
        if self.is_open():
            print("Already open.")
        else:
            self.__open=True
            print("Door open.")
    def close_door(self):
        if self.is_open() == False:
            print("Already closed.")
        else:
            self.__open=False
            print("Door closed.")
    def __str__(self):
        if self.is_open():
            return f"Garage {self.name}: {self.__cars} cars, open"
        else:
            return f"Garage {self.name}: {self.__cars} cars, closed"
    def __door_ok(self):
        return self.is_open()
    def __space_ok(self,n):
        if 0 < (n + self.__cars) < 6:
            return True
        else:
            return False
    def __cars_ok(self,n):
        if 0 <= self.__cars-n:
            return True
        else:
            return False
    def __ready_in(self,n):
        if self.__door_ok() and self.__space_ok(n):
            return True
        else:
            return False
    def can_enter(self,n):
        return self.__ready_in(n)
    def enter(self,n):
        if n<=0:
            print("Invalid number.")
        elif self.__door_ok() == False:
            print("Door closed.")
        elif self.__space_ok(n) == False:
            print("Garage full.")
        else:
            self.__cars+=n
            self.__moves+=1
            print(f"In: {n} car(s).")
    def leave(self,n):
        if n<=0:
            print("Invalid number.")
        elif self.__door_ok() == False:
            print("Door closed.")
        elif self.__cars_ok(n) == False:
            print("Not enough cars.")
        else:
            self.__cars-=n
            self.__moves+=1
            print(f"Out: {n} car(s).")
            

g = Garage (" G1 ", 2)
print (g)
print (g. is_open () )
print (g. get_cars () )
print (g. get_moves () )
g. close_door ()
g. open_door ()
g. open_door ()
print (g)

print (g. can_enter (1) )
print (g. can_enter (5) )
g. enter (1)
print (g. get_cars () )
print (g. get_moves () )
g. enter (4)
g. enter (0)
g. leave (10)
g. leave (2)
print (g. get_cars () )
g. leave (2)
g. close_door ()
g. enter (1)
g. open_door ()
g. open_door ()
print (g. get_moves () )
print (g)
