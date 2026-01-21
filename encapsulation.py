class a:
    __number=53
    def __ahmed(self):
        print("this is  private function")
    def python1(self):
        print("private varible",self.__number)
b=a()
b.python1()
b.__ahmed()