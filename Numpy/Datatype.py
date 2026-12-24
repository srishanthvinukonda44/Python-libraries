#string, integer, float, boolean, complex
'''import numpy as np
arr = np.array(['apple', 'banana', 'cherry'])
print(arr.dtype) #<U6'''


'''import numpy as np
arr = np.array([1, 2, 3, 4], dtype='i4')
print(arr)
print(arr.dtype)  #i u f s U'''


'''import numpy as np
arr = np.array([1, 2, 3, 4], dtype='S')
print(arr)
print(arr.dtype) #b'1'''


import numpy as np
arr = np.array([1.1, 2.1, 3.1])
newarr = arr.astype('i')
print(newarr)
print(newarr.dtype)   #astype(), i
