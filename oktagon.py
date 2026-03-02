import math
import matplotlib.pyplot as plt

class Oktagon:
    def __init__(self, storona):
        self.storona = storona
        self.k = 1 + math.sqrt(2)
        self.ugol = (math.pi/4 + math.pi/2, 'radian')
        
    def info(self):
        print("storona:", self.storona, "k:", self.k, "ugol:", self.ugol)

    def R_opis(self):
        return self.storona / (2 * math.sin(math.pi / 8))
    
    def r_vpis(self):
        return self.storona / (2 * math.tan(math.pi / 8))
    
    def S_opis(self):
        return math.pi * self.R_opis()**2
        
    def S_vpis(self):
        return math.pi * self.r_vpis()**2
        
    def perimetr(self):
        return 8 * self.storona
    
    def ploshad(self):
        return 2 * self.k * (self.storona ** 2)
    
    def risovat(self): 
        R = self.R_opis()
        r = self.r_vpis()
        angles = range(9)
        plt.plot([R*math.cos(a*math.pi/4) for a in angles], [R*math.sin(a*math.pi/4) for a in angles])
        plt.gca().add_patch(plt.Circle((0,0),R,fill=0,color='r'))
        plt.gca().add_patch(plt.Circle((0,0),r,fill=0,color='g'))
        plt.axis('equal')
        plt.show()
