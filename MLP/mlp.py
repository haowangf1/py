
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
        input_array = np.array(input_list,ndmin=2).T

        hidres = self.weight_input_hidden @ input_array
        hidres = self.activation_function(hidres)

        outres = self.weight_hidden_output @ hidres
        outres = self.activation_function(outres)

        return outres



    def train(self,input_list,target_list):
        inputarray = np.array(input_list,ndmin=2).T
        targetarray = np.array(target_list,ndmin=2).T

        hiddeninput = self.weight_input_hidden @  inputarray 
        hiddenoutput = self.activation_function(hiddeninput)

        outinput = self.weight_hidden_output @  hiddenoutput 
        finallyoutput = self.activation_function(outinput)

        """
        核心规律：
        - 正向传播:who @ hidden_outputs
        - 反向传播:who.T @ output_errors
        """
        output_errors  =  targetarray -  finallyoutput #输出层误差
        hidden_errors  =  self.weight_hidden_output.T @ output_errors

        """
        output_errors * finallyoutput(1-finallyoutput)  @ hiddenoutput.T) 
        计算的是误差函数对权重矩阵中每一个权重的偏导数的相反数 ，再乘self.lrate形成 一个梯度矩阵
        """
        self.weight_hidden_output += self.lrate* (output_errors * finallyoutput*(1-finallyoutput)  @ hiddenoutput.T) 
        self.weight_input_hidden  += self.lrate* (hidden_errors* hiddenoutput*(1-hiddenoutput) @ inputarray.T )
        





m = mlp(784,200,10,0.1)
print(m.query(list(range(0,784))))