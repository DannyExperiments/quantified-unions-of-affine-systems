from math import cos, sin, pi
from itertools import product
subtitle='Alternating Boolean quantifiers'
title='Which vertical fibers contain both bits?'
formula='Three affine planes'
alt='The height is x. Above the four base points (y,z), mark the bits supplied by x=0, x=y and x=z. Three fibers contain both bits. The fiber over (0,0) loses its upper point.'
notes=['The height is x. Above the four base points', '(y,z), mark the bits supplied by x=0, x=y and', 'x=z. Three fibers contain both bits. The fiber', 'over (0,0) loses its upper point.']
lines=[]
dots=[]
labels=[]
for y,z in product(range(2),repeat=2):
    def point(x):return (1.5*y-.75,1.5*z-.75,1.5*x-.75)
    lines.append(('grid',[point(0),point(1)]))
    for x in {0,y,z}:dots.append(('focus' if x else 'open',point(x)))
    if y or z:lines.append(('curve',[point(0),point(1)]))
