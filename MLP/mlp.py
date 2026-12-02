
import numpy as np


class mlp:
    def __init__(self,sizeof_inputnodes,sizeof_hiddennodes,sizeof_outputnodes,lrate):
        self.inputnodes = sizeof_inputnodes
        self.hiddennodes  = sizeof_hiddennodes
        self.outputnodes = sizeof_outputnodes
        self.lrate = lrate

        """
        对于权重矩阵来说，输入层决定列数(输出层节点数量决定对应于某个被输入节点，有多少个节点对应的权重需要乘)，被输入层决定行数(决定矩阵相册后的行数)
        """
        self.weight_input_hidden = np.random.normal(0,pow(self.inputnodes,-0.5),(self.hiddennodes,self.inputnodes))
        self.weight_hidden_output = np.random.normal(0,pow(self.hiddennodes,-0.5),(self.outputnodes,self.hiddennodes))
        self.activation_function = lambda x :  1/(1+ np.exp(-x))

        pass
    

    def query(self,input_list):
        input_array = np.array(input_list,ndmin=2)
        input_array = input_array.T

        hidres = self.weight_input_hidden @ input_array
        hidres = self.activation_function(hidres)

        outres = self.weight_hidden_output @ hidres
        outres = self.activation_function(outres)

        return outres



    def train(self,input_list,target_list):
        pass



m = mlp(8,4,2,0.01)
print(m.query([1,2,3,4,1,1,1,1]))