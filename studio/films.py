"""Draw the six original AfterNine shorts. Run from repository root."""
from PIL import Image,ImageDraw,ImageFont
import subprocess,random,math,json,os,concurrent.futures
shows=[
("Last Local","Mystery","ff805b",[
("The ticket","The last train left at 11:40.|At midnight, it came back.|Dad stood in the doorway.|We buried him last winter.|He handed me a ticket.|It had tomorrow’s date."),
("Return fare","I waited a day. Same platform.|This time, I read the fine print.|ONE MEMORY PER RIDE.|I gave up the day we lost him.|Dad stepped off the train.|Why was I crying?")]),
("Blue Hours","Romance","70dce9",[
("Window seat","Every night at nine,|the window across the bay|blinked twice. Our old code.|Tonight I blinked back.|My phone lit up.|“Who taught you Dad’s code?”"),
("The reply","“He did. On our first date.”|Three dots. Then a photograph.|Me, aged nineteen, laughing.|“He kept it in his wallet.”|At nine, we blinked twice.|This time, for him.")]),
("Red Orbit","Sci-fi","ed94ce",[
("Echo","Day 81. Alone on the moon.|I sent Earth a distress call.|My own voice replied.|“Don’t open the hatch.”|Then came a knock.|From inside my helmet."),
("Six seconds","I held my breath. Six seconds.|The knocking stopped.|I tapped once. Twice.|Six seconds later, it echoed.|I radioed my past self.|“Don’t open the hatch.”")])]
font=lambda name,size:ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}',name]).decode(),size)
bold=font('Montserrat:style=Bold',14)
typeface=[font('Playfair Display:style=Bold',s) for s in range(33,18,-1)]
def frame(k,t,line='',ep=0):
 r=random.Random(22)
 a=[(244,87,49),(35,152,186),(154,66,148)][k]; white='#ffebc6'; ink='#0b0a18'
 im=Image.new('RGB',(450,800)); d=ImageDraw.Draw(im)
 for y in range(800):
  f=max(0,1-abs(385-y)/390)**1.45
  d.line((0,y,450,y),tuple(int(b+(c-b)*f) for b,c in zip((10,9,23),a)))
 for i in range(100):
  x,y=r.randrange(450),r.randrange(340); v=int(143+90*math.sin(i+t));d.point((x,y),(v,v,v))
 x=220+int(math.sin(t*.19+ep)*39);y=254-int(25*math.cos(t*.18))
 radius=[94,60,133][k]
 d.ellipse((x-radius,y-radius,x+radius,y+radius),fill=[white,'#b1ffff','#ffab99'][k])
 if k==2:
  for i in range(13):
   yy=y-110+i*17;w=int((radius**2-(yy-y)**2)**.5)
   d.rectangle((x-w,yy,x+w,yy+i//2),fill='#db597d')
  d.line((0,y+79,450,y-75),fill=white,width=3)
  for j in range(3):
   pts=[(i,410+j*46+r.randint(-44,22)) for i in range(-20,501,40)]
   d.polygon(pts+[(500,800),(-20,800)],['#7b356f','#431d49',ink][j])
  xx=int(200+40*math.sin(t/4))
  d.rounded_rectangle((xx-18,432,xx+18,499),9,white);d.ellipse((xx-23,404,xx+23,450),white);d.ellipse((xx-12,409,xx+22,440),ink)
  for dx in [-12,8]:d.line((xx+dx,487,xx+dx,524),white,10)
 else:
  for layer in range(2):
   for i in range(-30,500,27):
    h=r.randrange(50,170);xx=i-int(t*(layer+1))%27
    d.rectangle((xx,440-h,xx+27,490),['#392439' if not k else '#205374',ink][layer])
    for z in range(440-h+6,440,12):
     if r.random()<.44:d.rectangle((xx+6,z,xx+10,z+4),white)
  d.rectangle((0,439,450,800),ink)
  if k:
   for i in range(110):
    yy=r.randrange(441,620);xx=r.randrange(450)+int(8*math.sin(i+t))
    d.line((xx,yy,xx+r.randrange(4,50),yy),['#226282','#123252'][i%2])
   for xx in (0,352):
    d.rectangle((xx,124,xx+98,630),ink)
    for yy in range(154,490,68):
     d.rectangle((xx+20,yy,xx+75,yy+42),white if yy==290 and (t+xx/352)%3<1 else '#193348')
  else:
   d.line((0,230,450,182),ink,3)
   for xx in [60,398]:d.rectangle((xx,176,xx+8,450),ink)
   for i in range(-1,5):
    xx=i*174+int(86*t)%174
    d.rounded_rectangle((xx,366,xx+172,469),9,'#a83735')
    for j in range(4):d.rounded_rectangle((xx+7+j*41,380,xx+37+j*41,420),4,white)
   d.rectangle((0,452,450,485),ink);d.line((0,485,450,485),white,2)
   d.ellipse((138,344,168,376),ink);d.rounded_rectangle((131,370,174,455),14,ink)
   for xx in (142,161):d.line((xx,432,xx,491),ink,10)
 if line:
  d.text((225,96),shows[k][0].upper()+'    /    0'+str(ep+1),font=bold,anchor='mm',fill=white)
  f=next(f for f in typeface if f.getlength(line)<420)
  d.text((225,638),line,font=f,anchor='mm',fill='white')
  d.rectangle((60,702,60+330*t/24,704),white)
 return im
def render(n):
 k,e=divmod(n,2); lines=shows[k][3][e][1].split('|')
 path='docs/media/e%d.mp4'%n
 p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','450x800','-r','15','-i','-','-f','lavfi','-i','anoisesrc=color=brown:amplitude=0.09:sample_rate=44100','-af','lowpass=f=440,tremolo=f=0.3:d=0.8,afade=t=in:d=1,afade=t=out:st=22:d=2','-t','24','-c:a','aac','-b:a','48k','-c:v','libx264','-threads','2','-preset','fast','-crf','21','-pix_fmt','yuv420p','-movflags','+faststart',path],stdin=subprocess.PIPE)
 for i in range(360):p.stdin.write(frame(k,i/15,lines[i//60],e).tobytes())
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 catalog=[]
 for k,(name,genre,color,eps) in enumerate(shows):
  frame(k,2).save('res/drawable/p%d.png'%k)
  for e,(title,_) in enumerate(eps):catalog.append(dict(id=2*k+e,show=name,genre=genre,color=color,title=title))
 json.dump(catalog,open('docs/catalog.json','w'),indent=2)
 with concurrent.futures.ProcessPoolExecutor(3) as pool:list(pool.map(render,range(6)))
