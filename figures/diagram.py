from math import cos, sin, pi
from itertools import product
subtitle='A punctured surface times a torus'
title='Each handle contributes two independent cycles'
formula='The target retracts to a rose'
alt='Four loops share one vertex in a genus-two surface spine. Taking a product with a circle adds one more independent cohomology class. Relative degree one forces all five classes to pull back independently.'
notes=['Four loops share one vertex in a genus-two', 'surface spine. Taking a product with a circle', 'adds one more independent cohomology class.', 'Relative degree one forces all five classes to', 'pull back independently.']
lines=[]
dots=[]
labels=[]
for i in range(4):
    angle=i*pi/2
    path=[]
    for j in range(81):
        t=2*pi*j/80
        x=.55*(1-cos(t))
        y=.41*sin(t)
        path.append((x*cos(angle)-y*sin(angle),x*sin(angle)+y*cos(angle),0))
    lines.append(('curve',path))
dots.append(('focus',(0,0,0)))
lines.append(('tangent',[(.38*sin(2*pi*j/80),0,.55*(1-cos(2*pi*j/80))) for j in range(81)]))
