import random
from random import shuffle


trainingsdata = [
                 [0,0,0],
                 [0,1,0],
                 [1,0,0],
                 [1,1,1]
                 ]
class Perceptron:
    def __init__(self,alpha):
        self.x0 = 1

        self.weights = [random.random(),random.random(),random.random()]

        self.alpha = alpha
        self.epoche = 0
        return

    def print_perceptron(self,x1,x2,output):
        w0, w1, w2 = self.weights
        x0 = self.x0

        print(f"""
            x0 = {x0} ----(w0={w0})----\\
                                       \\
            x1 = {x1} ----(w1={w1})----- >---- output = {output}
                                       /
            x2 = {x2} ----(w2={w2})----/
            """)
        return

    def heavifunction(self,x1,x2)->int:
        if(self.x0*self.weights[0]+x1*self.weights[1]+x2*self.weights[2] > 0):
            return 1
        else:
            return 0


    def trainPerceptron(self):

        indexes = [i for i in range(0,len(trainingsdata))]
        shuffle(indexes)
        for idx in indexes:
            x1 = trainingsdata[idx][0]
            x2 = trainingsdata[idx][1]
            output = self.heavifunction(x1, x2)
            delta = trainingsdata[idx][2]-output

            inputs = [self.x0,x1,x2]
            if delta == 0:
                self.print_perceptron(x1,x2,output)
                continue
            for i in range(len(self.weights)):
                self.weights[i] = self.weights[i]+delta*inputs[i]*self.alpha
            output = self.heavifunction(x1, x2)

            self.print_perceptron(x1,x2,output)
            self.epoche += 1





    def testPerceptron(self) -> bool:
        for i in range(len(trainingsdata)):
            if self.heavifunction(trainingsdata[i][0],trainingsdata[i][1]) != trainingsdata[i][2]:
                return False
        return True


if __name__ == '__main__':
    andg = Perceptron(0.1)
    while(not andg.testPerceptron()):
        andg.trainPerceptron()
    print("fertiges perceptron: \n")
    for i in range(len(trainingsdata)):
        andg.print_perceptron(trainingsdata[i][0],trainingsdata[i][1],andg.heavifunction(trainingsdata[i][0],trainingsdata[i][1]))
    print(f"""\n\n\n Perzeptron fertig es hat {andg.epoche} Epochen gebraucht\n\n\n""")

