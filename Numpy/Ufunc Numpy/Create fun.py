                                    #Create func
'''import numpy as np

if type(np.add) == np.ufunc:
  print('add is ufunc')
else:
  print('add is not ufunc')'''


                                            #Arithmetic
'''import numpy as np

arr1 = np.array([10, 11, 12, 13, 14, 15])
arr2 = np.array([20, 21, 22, 23, 24, 25])

newarr = np.add(arr1, arr2)

print(newarr)'''


                                         #Rounding Decimals
#trunc() & fix(), Floor(), ceil()
'''import numpy as np

arr = np.around(3.1666, 2)

print(arr)'''


                                               #Numpy logs
'''import numpy as np

arr = np.arange(1, 10)

print(np.log(arr))'''


                        #summution, Product, Cumulative sum, Difference
'''import numpy as np

arr = np.array([10, 15, 25, 5])

newarr = np.diff(arr, n=2)

print(newarr)'''


                                                #LCM & GCD
'''import numpy as np

num1 = 4
num2 = 6

x = np.lcm(num1, num2)

print(x)'''


                                             #Trignometric func
import numpy as np

arr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])

x = np.sin(arr)

print(x)

