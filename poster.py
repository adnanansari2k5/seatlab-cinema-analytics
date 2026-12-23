from PIL import Image, ImageDraw, ImageFont
from audit import layouts,capacity
from matplotlib.font_manager import FontProperties,findfont
im=Image.new('RGB',(1440,1500),'#101023')
d=ImageDraw.Draw(im)
white='#fff6ed';gold='#ffcb71';pink='#ff819c';grey='#bcb9d5';dark='#393850';mint='#62e0c7'
def text(x,y,msg,size,color=white,bold=False,anchor='la'):
    f=ImageFont.truetype(findfont(FontProperties(family='DejaVu Sans',weight='bold' if bold else 'normal')),size)
    d.text((x,y),msg,font=f,fill=color,anchor=anchor)
text(76,60,'SEATLAB   /   CINEMA OPERATIONS',26,gold,True)
text(1364,60,'ADNAN ALAM',26,grey,True,'ra')
text(70,131,'40 empty seats.',92,white,True)
text(70,241,'How many pairs can sit together?',65,white,True)
text(77,355,'Same 100-seat cinema. Same 60 bookings. Only the seating pattern changes.',31,grey)
for x,title,rows,color in [(74,'SCATTERED',list(layouts())[1],pink),(740,'GROUPED', ['1111110000']*10,mint)]:
    d.rounded_rectangle((x,455,x+624,1148),34,'#1e1e36')
    text(x+39,494,title,26,color,True)
    value=sum(capacity(row,2) for row in rows)
    text(x+39,544,f'{value} pairs',54,white,True)
    d.arc((x+66,640,x+558,700),185,355,fill=grey,width=4)
    for i,row in enumerate(rows):
        k=0
        while k<10:
            a=x+81+k*47;b=690+i*42
            if row[k:k+2]=='00':
                d.rounded_rectangle((a,b,a+81,b+30),9,color)
                d.line((a+40,b+5,a+40,b+25),'#131328',3)
                k+=2
            else:
                d.rounded_rectangle((a,b,a+34,b+30),8,dark if row[k]=='1' else gold)
                k+=1
for x,col,s in [(84,pink,'Pair'),(260,mint,'Pair'),(440,gold,'Unmatched free seat'),(980,dark,'Booked seat')]:
    d.rounded_rectangle((x,1195,x+31,1226),7,col)
    text(x+49,1191,s,27,white)
d.line((76,1280,1364,1280),dark,2)
text(76,1310,'Across 500 random layouts, 5 to 14 pairs fit.',43,white,True)
text(76,1392,'Synthetic data   /   6 booked per row   /   Same-row seats only   /   AI-assisted',27,grey)
im.save('seatlab.png')
