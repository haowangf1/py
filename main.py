import numpy as np

inputlist =  [1,2,3]

print(np.array(inputlist,ndmin=2).T)

print(type(np.array(inputlist,ndmin=1).T))