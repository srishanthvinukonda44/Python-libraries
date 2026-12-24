                                                  #Data Dist
'''from numpy import random

x = random.choice([3, 5, 7, 9], p=[0.1, 0.3, 0.6, 0.0], size=(3, 5))

print(x)'''


                                                   #Normal
'''from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.normal(size=1000), kind="kde")

plt.show()'''



'''from numpy import random

x = random.normal(loc=1, scale=2, size=(2, 3))

print(x)'''


                                          #Binomial
'''from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns

sns.displot(random.binomial(n=10, p=0.5, size=1000))

plt.show()'''


                                         #Poisson
'''from numpy import random

x = random.poisson(lam=2, size=10)

print(x)'''


                                                  #Uniform
'''from numpy import random

x = random.uniform(size=(2, 3))

print(x)'''


                                                    #Logistic
'''from numpy import random

x = random.logistic(loc=1, scale=2, size=(2, 3))

print(x)'''


                                                      #Multinomial
'''from numpy import random

x = random.multinomial(n=6, pvals=[1/6, 1/6, 1/6, 1/6, 1/6, 1/6])

print(x)'''


                                             #Exponential
from numpy import random

x = random.exponential(scale=2, size=(2, 3))

print(x)


                                #Chisquare , Rayleigh , Pareto , Zipf
'''x = random.chisquare(df=2, size=(2, 3))
x = random.rayleigh(scale=2, size=(2, 3))
x = random.pareto(a=2, size=(2, 3))
x = random.zipf(a=2, size=(2, 3))
'''