import cadquery as q
from pathlib import Path
from math import *
out=Path('models')
silver=(.73,.77,.81);dark=(.052,.064,.073);bronze=(.9,.65,.23);steel=(.46,.49,.54);ivory=(.94,.91,.82);glass=(.055,.11,.165);amber=(.82,.42,.075)
def box(x,y,z,w,d,h,r=0,axis='Z'):
 a=q.Workplane().box(w,d,h)
 if r:a=a.edges('|'+axis).fillet(r)
 return a.translate((x,y,z+h/2))
def cyl(x,y,z,r,h):
 return q.Workplane().circle(r).extrude(h).translate((x,y,z))
def add(a,c):
 asm.add(a.val(),color=q.Color(*c))
def save(name):
 global asm
 asm.export(str(out/(name+'.step')))
 asm=q.Assembly()
asm=q.Assembly()
# Run in Cube40 using Python + CadQuery 2.8. All distances in mm.
out.mkdir(exist_ok=True)
blue=(.04,.27,.5);green=(.04,.35,.22);black=(.06,.07,.09)
def module(name,x,y):
 global asm
 asm=q.Assembly();globals()['org']=(x,y)
def b(x,y,z,w,d,h,c,r=.1):
 add(box(x-org[0],org[1]-y,z,w,d,h,r),c)
def pin(x,y,z=-2.5,h=4):
 b(x,y,z,.64,.64,h,bronze,.04)
module('U1',9.38,3)
for x in (9.38,24.62):
 b(x,11.89,0,2.5,20.32,2.54,dark)
 for i in range(8):pin(x,3+i*2.54,-2.6,6.7)
save('U1')
module('J1',25.89,42.5)
b(17,22.5,11.04,34,44,1.6,blue,.55)
b(17,22.5,12.64,33,35,2.4,black)
b(17,22.5,15.04,27.72,27.72,.1,glass)
for i in range(8):
 x=25.89-i*2.54
 pin(x,42.5,-2.6,2.6)
 pin(x,42.5,8.5,4.94)
 b(x,42.5,12.64,1.6,1.6,.1,bronze)
b(17,42.5,0,20.32,2.54,8.5,dark)
b(17,42.5,8.5,20.32,2.54,2.54,black)
save('J1')
def slab(z,w,d,h,r=.4):return box(17,-22.5,z,w,d,h,r)
base=slab(-6,50,50,17.44,5).edges('<Z').fillet(1.35).edges('>Z').fillet(.32).cut(slab(-4,46,46,18,3))
base=base.union(box(17,.48,1.25,15,.20,7.7,1.55,'Y')).cut(box(17,2.33,1.65,13.6,3,6.9,1.6,'Y')).cut(box(17,1.5,3.62,8.84,5,2.96,1.475,'Y'))
def ring(z,w,r):
 return slab(z,w,w,.1,r).faces('<Z').wires().val()
roof=q.Solid.makeLoft([ring(14.65,50,5),ring(17.5,45.4,2.7)],True)
cap=slab(10,50,50,4.65,5).edges('<Z').fillet(.32).union(roof)
cap=cap.cut(slab(9,35.2,45.2,5.1,1)).cut(slab(13.9,29.2,29.2,6,.6)).cut(slab(15.9,40.7,40.7,4,.55))
for x in [-5,39]:cap=cap.cut(box(x,-22.5,15.92,6,12,4,1.8))
for x in [-3.5,37.5]:
 for y in [-6,-39]:
  base=base.union(cyl(x,y,-4,3,15.44)).cut(cyl(x,y,-7,1.18,20)).cut(cyl(x,y,-7,2.2,3))
  cap=cap.cut(cyl(x,y,9,.83,5.9))
cap=cap.translate((0,0,1.44))
# Integral display shelves and transverse webs. Nominal Z at the lower TFT face.
for sign in [-1,1]:
 x=17+sign*15.45
 base=base.union(box(x,-22.5,-4,2.6,42,15.04,.55))
 for y in [-6,-22.5,-39]:
  base=base.union(box(17+sign*19.45,y,-4,7.9,1.8,15.04,.4))
 for y in [-2.65,-42.35]:
  cap=cap.union(box(17+sign*15.4,y,12.84,5.5,3.2,2.7,.38))
for x in [5.95,28.05]:
 for y in [-38.5,-2.5]:
  base=base.union(cyl(x,y,-4,2.15,2.4)).cut(cyl(x,y,-5.15,.82,4))
for n,a in [('Base',base),('Bezel',cap)]:
 assert a.val().isValid() and len(a.solids().vals())==1
 q.exporters.export(a,'case/'+n+'.step')
 q.exporters.export(a.translate((0,0,-a.val().BoundingBox().zmin)),'case/'+n+'.stl',tolerance=.015,angularTolerance=.1)
full=q.Assembly()
for a,n,c in [(base,'Base',dark),(cap,'Bezel',black),(slab(17.34,40,40,40),'Prism',(.5,.8,.95,.23))]:
 full.add(a,name=n,color=q.Color(*c))
if Path('docs/PCB.step').exists():
 pcb=q.importers.importStep('docs/PCB.step').translate((0,0,-1.595))
 full.add(pcb,name='PCB')
 full.export('case/Assembly.step')
 for a in (base,cap):
  v=a.intersect(pcb)
  print('Volume mm3',sum(i.Volume() for i in v.solids().vals()))
# Removable insert, nominal 30 mm prism
adapter=slab(0,40.2,40.2,2.5,.8).cut(slab(.9,30.6,30.6,3,.5)).cut(slab(-.5,28.5,28.5,4,.5))
for x in [0,34]:adapter=adapter.cut(box(x,-22.5,.92,7,10,3,1))
assert adapter.val().isValid()
for ext in ['stl','step']:q.exporters.export(adapter,'case/Insert30.'+ext)
import cadquery as q
def slab(w,z,h,r):
 return q.Workplane().box(w,w,h).edges('|Z').fillet(r).translate((0,0,z+h/2))
a=slab(40.2,0,2.6,.85).cut(slab(26,.9,3,.5)).cut(slab(23.8,-.5,4,.45))
for x in [-17,17]:a=a.cut(q.Workplane().box(9,10,3).edges('|Z').fillet(1.3).translate((x,0,2.42)))
assert len(a.solids().vals())==1 and a.val().isValid()
assert not a.intersect(slab(25.4,.9,25.4,.01)).solids().vals()
for ext in ('stl','step'):q.exporters.export(a,'case/Insert25_4.'+ext)
