
import numpy as np

print('yes')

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
        output_delta = output_errors * finallyoutput * (1 - finallyoutput)
        hidden_errors = self.weight_hidden_output.T @ output_delta

        """
        output_errors * finallyoutput(1-finallyoutput)  @ hiddenoutput.T) 
        计算的是误差函数对权重矩阵中每一个权重的偏导数的相反数 ，再乘self.lrate形成 一个梯度矩阵
        """
        self.weight_hidden_output += self.lrate* (output_errors * finallyoutput*(1-finallyoutput)  @ hiddenoutput.T) 
        self.weight_input_hidden  += self.lrate* (hidden_errors* hiddenoutput*(1-hiddenoutput) @ inputarray.T )
        



inputnodes = 784
hiddennodes = 200
outputnodes = 10
lrate = 0.1
m = mlp(inputnodes,hiddennodes,outputnodes,lrate)


with open("MLP/numpy版本/mnist_dataset/mnist_train_100.csv",'r') as f:
    data_list = f.readlines()


epos = 30 
for e in range(epos):
   for data in data_list:
       allvalues = data.split(',')
       inputlist = np.asarray(allvalues[1:] ,dtype=float)
       inputlist = (inputlist /255.0 * 0.99) + 0.01
       targetlist = np.zeros(10) +  0.01
       targetlist[int(allvalues[0])] = 0.99
       m.train(inputlist,targetlist)
       

with open("MLP/numpy版本/mnist_dataset/mnist_test_10.csv",'r') as f:
    test_list = f.readlines()
    
for testdata in test_list:
    alltestvalues = testdata.split(',')
    test_input_list = np.asarray(alltestvalues[1:],dtype=float)
    test_input_list = (test_input_list/255.0 * 0.99)+0.01
    print(m.query(test_input_list))
    print('\n')
    


