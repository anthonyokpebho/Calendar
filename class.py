class PacificRim :
    jeager3="Striker Eureka"
    def __init__(self,name):
        self.jeager1="Gipsy Danger"
        self.jeager2="Crimson Typhoon"
        self.jeager4=name
    def roles(self):
        print("hi")
        print("This planet was saved by",self.jeager1,self.jeager2,self.jeager3,self.jeager4)

obj=PacificRim("Saber Athena")
obj.jeager2="Black Alpha"
obj.roles()
    
    