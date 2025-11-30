"""
what's subclass?
"""

##1
print("##1")
from collections.abc import Sequence, Hashable
print(issubclass(str,Sequence))
print(issubclass(str,Hashable))

##2 -- False
print("##2")
class a:
	def find(self):
		pass

class b():
	def find(self):
		pass

print(issubclass(b,a))

##3 --virtual subclass
print("##3")

import abc

class c(metaclass=abc.ABCMeta):
    @abc.abstractmethod
    def find(self):
        print("find is called")

class d():
	pass

#c.register(d)
print(issubclass(d,c))


##4 -- type
print(type(c))
print(type(d))

##5 mro
print(d.__mro__)


