
##1 -- method vs built-in-methods

class a:
	def __init__(self):
		pass
	def print(self):
		print("this is class a")


print(a().print)
print(str.endswith)

s = "Hadush"
print(type(a().print))
print(type(s.endswith))

##2 --inspect
import inspect
print(inspect.getsource(a.print))