# pylint_low_score_example.py

x=1
y=2
Z=3

def f(a,b,c):
  d=a+b
  if d>10:
        print("BIG")
  else:
   print("small")
  for i in range(0,10):
        if i%2==0:
                 print("even",i)
        else:
                 print("odd",i)
  return d+Z+c

def g():
    print("Hello world")
    print("This function does many things but actually it does nothing useful at all and has a very long line that will probably annoy pylint a lot because it exceeds the recommended line length by a wide margin so we keep typing and typing and typing just to make it worse and worse")

def h():
    pass

class a:
  def __init__(self,x):
   self.x=x
  def doStuff(self,y):
        if y==True:
         print("yes")
        else:
              print("no")