#!/usr/bin/env python3
"""
Create four original 5-minute bilingual animated English-learning films.
10 fps character animation is rendered at 640x360 (360p) and encoded as H.264.
Each film has five acts, moving characters, changing dialogue captions,
English voice-over and original instrumental music.
"""
from pathlib import Path
import math, subprocess, sys, wave, shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT=Path(sys.argv[1] if len(sys.argv)>1 else "media")
OUT.mkdir(parents=True,exist_ok=True)
W,H,FPS,DURATION,SR=640,360,10,300,22050
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(size,bold=False):
    try:return ImageFont.truetype(BOLD if bold else FONT,size)
    except OSError:return ImageFont.load_default()
def wrap(draw,text,f,width):
    out=[];line=""
    for word in text.split():
        test=(line+" "+word).strip()
        if draw.textbbox((0,0),test,font=f)[2] <= width: line=test
        else:
            if line:out.append(line)
            line=word
    if line:out.append(line)
    return out

STORIES=[
{
 "slug":"the-paper-bridge","title":"The Paper Bridge","kind":"bridge",
 "people":[("Nara","#ef947f"),("Leo","#77a9e0")],
 "palettes":[("#bfe4f5","#d8f2dc"),("#f6e4cb","#a9d6c7"),("#b9d7f3","#79b7b7"),("#f5d9c5","#8fbea8"),("#d4eafc","#a4d4ba")],
 "acts":[
  ("A Folded Map","Nara discovers a hand-drawn map after a heavy rain.","Nara menemukan peta gambar tangan setelah hujan deras.","The map shows two neighborhoods separated by a wide river. Nara asks Leo to help her find a safe way across."),
  ("A Community Plan","Nara and Leo listen to their neighbors and draw a bridge plan.","Nara dan Leo mendengarkan para tetangga lalu menggambar rencana jembatan.","The friends gather ideas, measure the riverbank, and choose a design that everyone can understand."),
  ("Building Together","The neighbors carry wooden planks and build the crossing together.","Para tetangga membawa papan kayu dan membangun jalan penghubung bersama.","Each person brings a useful skill. Nara checks the plan while Leo carefully places the final planks."),
  ("The First Crossing","A child walks across the finished bridge while everyone watches.","Seorang anak berjalan menyeberangi jembatan yang selesai saat semua orang memperhatikan.","The bridge feels steady. The two neighborhoods are connected again, and the neighbors greet one another."),
  ("Connected Places","Nara and Leo celebrate a project made possible by teamwork.","Nara dan Leo merayakan proyek yang berhasil karena kerja sama.","Nara learns that clear communication and small helpful actions can bring a whole community closer.")
 ]
},
{
 "slug":"little-music-makers","title":"Little Music Makers","kind":"music",
 "people":[("Mia","#86cfa7"),("Ari","#f0a18d")],
 "palettes":[("#efdcf2","#a9bfe6"),("#d8edff","#a6d8d0"),("#f5e3cf","#d5abd0"),("#d8e9fa","#aebbe6"),("#f2dfe7","#a4d8cf")],
 "acts":[
  ("The Quiet Music Room","Mia and Ari discover an unused music room at school.","Mia dan Ari menemukan ruang musik yang tidak terpakai di sekolah.","The room is quiet, but it has a piano, a guitar, and a small drum. The friends decide to make a gentle song."),
  ("Choosing a Sound","They try different notes and listen to how the instruments fit.","Mereka mencoba nada yang berbeda dan mendengarkan kecocokan alat musik.","Mia tests a piano melody while Ari finds a steady rhythm. They agree to keep the music simple."),
  ("Practice Together","The friends rehearse, make mistakes, and try again.","Kedua teman berlatih, membuat kesalahan, lalu mencoba lagi.","They count the beat, listen carefully, and help each other. Every small practice makes the song clearer."),
  ("A Friendly Concert","The students perform their original instrumental piece for classmates.","Para siswa memainkan karya instrumental orisinal untuk teman sekelas.","The room fills with warm music. Their classmates clap along and smile at the performance."),
  ("A New Tradition","Mia and Ari invite more students to create music together.","Mia dan Ari mengajak lebih banyak siswa untuk membuat musik bersama.","They learn that creativity grows when everyone gets a chance to contribute.")
 ]
},
{
 "slug":"the-cloud-library","title":"The Cloud Library","kind":"library",
 "people":[("Zee","#80b9dc"),("Nova","#f1b18f")],
 "palettes":[("#c9e5ff","#a6c9e8"),("#dfddf8","#aec9e9"),("#cde5f4","#9ccdd8"),("#e9e0fb","#b4c8ed"),("#d8efff","#9bc9d4")],
 "acts":[
  ("A Floating Book","A bright book floats into the library beside the window.","Sebuah buku bercahaya melayang ke perpustakaan dekat jendela.","Zee and Nova notice a book drifting through the air. Its pages shine like little stars."),
  ("Words Among Stars","The open pages reveal useful words from many places.","Halaman yang terbuka menampilkan kosakata berguna dari banyak tempat.","The friends read each word aloud and connect it with a simple everyday example."),
  ("The Reading Circle","Zee and Nova invite their friends to read a short story.","Zee dan Nova mengajak teman-temannya membaca cerita pendek.","Everyone takes a turn reading. When a word is difficult, the group explains it with a picture and an example."),
  ("A Shared Discovery","The friends arrange the words into a story of their own.","Para teman menyusun kosakata itu menjadi cerita buatan mereka.","A small idea becomes a complete story. Each person adds one sentence and listens to the others."),
  ("Keep Exploring","The cloud library opens its doors to curious learners.","Perpustakaan awan membuka pintunya bagi para pelajar yang ingin tahu.","Zee and Nova learn that curiosity, reading, and sharing ideas make learning grow.")
 ]
},
{
 "slug":"a-map-of-kindness","title":"A Map of Kindness","kind":"kindness",
 "people":[("Lio","#e8a0ad"),("Mara","#86b9d8")],
 "palettes":[("#f4e6d5","#a4d2ae"),("#dceddf","#a5ccb8"),("#f5e1d9","#a7cdb5"),("#e0eaf8","#9fc9b0"),("#f8e8d5","#90c1a5")],
 "acts":[
  ("The First Note","Lio finds a note inviting neighbors to share helpful ideas.","Lio menemukan catatan yang mengajak tetangga berbagi ide bermanfaat.","The note asks everyone to mark places where people can learn, rest, and help one another."),
  ("A Helpful Route","Lio and Mara draw a route connecting useful places.","Lio dan Mara menggambar rute yang menghubungkan tempat-tempat bermanfaat.","They mark the library, the community garden, and the learning center on a large neighborhood map."),
  ("Many Small Actions","Neighbors add their own helpful ideas to the map.","Para tetangga menambahkan ide baik mereka ke peta.","One person shares books, another teaches a skill, and another helps keep the garden clean."),
  ("A Growing Community","More friends join and follow the route together.","Lebih banyak teman bergabung dan mengikuti rute itu bersama.","The map becomes brighter as new places and helpful actions are added."),
  ("The Map Continues","Lio learns that kindness grows one small action at a time.","Lio belajar bahwa kebaikan tumbuh melalui tindakan kecil.","The friends keep the map open for new ideas. Kindness becomes a journey everyone can join.")
 ]
}
]

def gradient(top,bottom):
    a=np.array([int(top[i:i+2],16) for i in (1,3,5)],dtype=np.float32)
    b=np.array([int(bottom[i:i+2],16) for i in (1,3,5)],dtype=np.float32)
    arr=np.zeros((H,W,3),dtype=np.uint8)
    for y in range(H):
        t=y/(H-1);arr[y,:,:]=(a*(1-t)+b*t).astype(np.uint8)
    return Image.fromarray(arr,"RGB")

def background(kind,act,palette):
    im=gradient(*palette);d=ImageDraw.Draw(im,"RGBA")
    # Each act has a different location/composition rather than a repeated poster.
    d.ellipse((500,20,590,110),fill=(255,245,205,220))
    if kind=="bridge":
        if act==0:  # discovery at the rainy riverbank
            d.polygon([(0,190),(0,130),(95,112),(200,158),(300,120),(420,162),(540,115),(640,150),(640,285)],fill=(84,151,119,255))
            d.rectangle((0,252,640,360),fill=(61,144,177,255))
            for x,c in [(25,"#f0c28e"),(535,"#ddd7f4")]:
                d.rectangle((x,175,x+65,260),fill=c,outline="#67576f",width=3)
                d.polygon([(x-7,179),(x+32,145),(x+72,179)],fill="#79649f")
            d.rounded_rectangle((255,205,390,250),radius=7,fill=(255,249,222,255),outline="#806f87",width=3)
            d.line((275,230,310,212,346,237,371,216),fill="#4f8d98",width=3)
            d.text((322,265),"RIVER MAP",font=font(11,True),fill="#fff",anchor="mm")
        elif act==1:  # planning table and blueprint
            d.rectangle((0,210,640,360),fill=(60,143,174,255))
            d.polygon([(0,190),(0,130),(130,115),(250,160),(375,115),(520,155),(640,125),(640,240)],fill=(83,148,117,255))
            d.rounded_rectangle((115,120,525,288),radius=18,fill=(145,93,62,255),outline=(91,59,54,255),width=5)
            d.rounded_rectangle((145,138,495,265),radius=8,fill=(251,246,225,255),outline=(110,88,111,255),width=3)
            d.line((175,218,465,218),fill=(66,137,172,255),width=5)
            d.arc((215,158,420,260),180,360,fill=(124,101,158,255),width=8)
            d.text((320,161),"BRIDGE PLAN",font=font(15,True),fill="#51466c",anchor="mm")
            for x in (190,450):d.ellipse((x-5,210,x+5,220),fill="#e58a77")
        elif act==2:  # active construction site
            d.rectangle((0,255,640,360),fill=(67,148,179,255))
            d.polygon([(0,205),(0,160),(110,130),(240,185),(365,145),(500,190),(640,140),(640,255)],fill=(83,149,118,255))
            d.line((175,238,465,238),fill=(151,99,65,255),width=18)
            for x in range(190,470,45):
                d.rectangle((x,220,x+12,300),fill=(139,93,65,255),outline=(81,61,55,255),width=2)
            for y in (205,222):d.line((190,y,465,y),fill=(193,143,91,255),width=10)
            d.rectangle((40,236,135,260),fill=(183,130,82,255),outline=(91,67,51,255),width=3)
        elif act==3:  # finished bridge and first crossing
            d.rectangle((0,248,640,360),fill=(58,150,183,255))
            d.polygon([(0,220),(0,165),(100,130),(215,170),(340,130),(480,175),(640,125),(640,260)],fill=(86,157,118,255))
            d.line((160,245,500,245),fill=(173,118,76,255),width=24)
            d.line((160,218,500,218),fill=(132,93,67,255),width=10)
            for x in range(175,500,35):
                d.line((x,218,x,248),fill=(120,83,64,255),width=4)
            d.line((155,211,505,211),fill=(213,179,127,255),width=6)
            for x in (50,555):d.ellipse((x,105,x+20,125),fill=(255,247,202,240))
        else:  # wide celebration shot
            d.rectangle((0,245,640,360),fill=(61,148,177,255))
            d.polygon([(0,210),(0,143),(100,112),(230,165),(360,118),(510,163),(640,120),(640,252)],fill=(73,155,112,255))
            d.line((95,250,545,250),fill=(174,121,81,255),width=25)
            d.line((95,222,545,222),fill=(131,91,65,255),width=10)
            for x in range(110,545,38):d.line((x,222,x,250),fill=(120,82,61,255),width=4)
            for x in range(80,600,75):
                d.ellipse((x,95,x+13,108),fill=(255,223,139,235))
                d.line((x+6,85,x+6,70),fill=(255,255,255,180),width=2)
    elif kind=="music":
        if act==0:  # entering an empty music room
            d.rectangle((0,250,640,360),fill=(115,83,105,255))
            d.rounded_rectangle((70,58,210,255),radius=12,fill=(211,230,241,255),outline=(98,75,112,255),width=6)
            d.line((140,60,140,252),fill=(103,92,119,255),width=4)
            d.rectangle((385,160,555,275),fill=(255,255,255,110),outline=(90,73,105,255),width=4)
            d.rounded_rectangle((405,178,535,260),radius=7,fill=(112,82,119,255))
            d.ellipse((445,195,510,260),fill=(193,132,75,255),outline=(75,54,52,255),width=4)
            d.text((320,90),"MUSIC ROOM",font=font(20,True),fill="#fff",anchor="mm")
        elif act==1:  # instrument close-up
            d.rectangle((0,258,640,360),fill=(109,78,106,255))
            d.rounded_rectangle((50,145,410,290),radius=10,fill=(249,246,255,255),outline=(73,63,94,255),width=5)
            for x in range(65,400,26):d.line((x,153,x,283),fill=(104,96,124,255),width=2)
            for x in (95,147,225,278,356):d.rounded_rectangle((x,150,x+15,210),radius=2,fill=(58,53,75,255))
            d.line((490,220,570,93),fill=(161,104,61,255),width=12)
            d.ellipse((462,230,535,300),fill=(190,124,70,255),outline=(84,55,49,255),width=4)
            d.ellipse((482,249,516,285),fill=(79,50,49,255))
        elif act==2:  # rehearsal circle
            d.rectangle((0,255,640,360),fill=(96,85,123,255))
            d.ellipse((150,175,490,305),fill=(181,142,111,255),outline=(92,68,64,255),width=5)
            d.rounded_rectangle((70,80,270,225),radius=10,fill=(245,243,255,235),outline=(93,78,119,255),width=4)
            for x in range(88,260,24):d.line((x,90,x,215),fill=(89,81,113,255),width=2)
            for x in (113,160,209,238):d.rectangle((x,92,x+12,157),fill=(52,49,69,255))
            d.text((385,105),"REHEARSAL",font=font(18,True),fill="white",anchor="mm")
        elif act==3:  # concert stage
            d.rectangle((0,0,640,360),fill=(40,35,71,255))
            d.polygon([(0,0),(110,0),(180,360),(0,360)],fill=(138,54,88,255))
            d.polygon([(640,0),(530,0),(460,360),(640,360)],fill=(138,54,88,255))
            d.rectangle((100,240,540,360),fill=(91,64,103,255))
            for x in (140,320,500):d.polygon([(x,20),(x-90,225),(x+90,225)],fill=(255,228,151,44))
            d.text((320,65),"FRIENDLY CONCERT",font=font(20,True),fill="#fff",anchor="mm")
        else:  # audience and celebration
            d.rectangle((0,0,640,360),fill=(41,34,72,255))
            d.rectangle((80,120,560,280),fill=(94,66,116,255))
            for x in range(45,620,55):
                y=270+(x%3)*10
                d.ellipse((x,y,x+25,y+27),fill=(42,49,70,255))
                d.rounded_rectangle((x-2,y+22,x+28,345),radius=9,fill=(78,84,111,255))
            d.polygon([(150,0),(320,260),(490,0)],fill=(255,241,184,32))
            d.text((320,65),"MUSIC FOR EVERYONE",font=font(20,True),fill="#fff",anchor="mm")
    elif kind=="library":
        if act==0:  # quiet library with open window
            d.rectangle((0,260,640,360),fill=(115,91,135,255))
            d.rectangle((70,45,330,245),fill=(113,94,145,255),outline=(245,245,255,255),width=7)
            d.line((200,50,200,245),fill=(245,245,255,255),width=5)
            for x in (370,475,560):
                d.rectangle((x,65,x+55,250),fill=(107,75,133,255))
                for y,c in [(85,"#f5d89b"),(125,"#a5d6d3"),(165,"#e8b3c8"),(205,"#b4b8eb")]:d.rectangle((x+5,y,x+49,y+28),fill=c)
            d.text((200,290),"ORBIT ACADEMY LIBRARY",font=font(15,True),fill="white",anchor="mm")
        elif act==1:  # floating glowing book
            d.rectangle((0,270,640,360),fill=(119,100,142,255))
            d.ellipse((155,45,485,300),fill=(255,255,255,35))
            d.rounded_rectangle((235,100,410,270),radius=12,fill=(255,248,208,255),outline=(111,91,151,255),width=5)
            d.polygon([(244,112),(322,130),(322,256),(244,240)],fill=(250,225,166,255))
            d.polygon([(322,130),(401,112),(401,240),(322,256)],fill=(205,228,252,255))
            d.line((322,130,322,256),fill=(114,94,144,255),width=3)
            d.text((322,180),"ABC",font=font(26,True),fill="#7161a0",anchor="mm")
        elif act==2:  # reading circle
            d.rectangle((0,250,640,360),fill=(104,87,133,255))
            d.ellipse((100,170,540,340),fill=(185,140,102,255),outline=(98,68,76,255),width=6)
            d.rounded_rectangle((250,135,395,245),radius=9,fill=(253,248,229,255),outline=(105,89,143,255),width=4)
            d.polygon([(257,145),(322,158),(322,229),(257,217)],fill=(246,220,161,255))
            d.polygon([(322,158),(388,145),(388,217),(322,229)],fill=(201,226,247,255))
            d.text((320,90),"READING CIRCLE",font=font(18,True),fill="white",anchor="mm")
        elif act==3:  # story-building wall
            d.rectangle((0,250,640,360),fill=(110,83,122,255))
            d.rounded_rectangle((100,50,540,245),radius=10,fill=(40,76,91,255),outline=(223,224,216,255),width=6)
            for i,word in enumerate(["WHO","WHERE","WHAT","WHY"]):
                x=145+i*105;d.rounded_rectangle((x,110,x+78,168),radius=7,fill=(255,243,191,255))
                d.text((x+39,139),word,font=font(11,True),fill="#5b5276",anchor="mm")
            d.text((320,205),"MAKE A STORY",font=font(17,True),fill="white",anchor="mm")
        else:  # galaxy library
            d.rectangle((0,0,640,360),fill=(36,31,78,255))
            for j in range(50):
                x=(j*79)%640;y=(j*37)%360
                d.ellipse((x,y,x+3,y+3),fill=(255,255,255,190))
            d.rounded_rectangle((175,72,465,286),radius=15,fill=(249,246,255,245),outline=(150,133,195,255),width=5)
            for x,y,c in [(220,125,"#eac98e"),(300,160,"#9dd7d1"),(378,120,"#e7aabe"),(256,220,"#b7b6ea"),(365,225,"#d4e8f4")]:
                d.rectangle((x,y,x+42,y+52),fill=c,outline=(90,80,117,255),width=2)
            d.text((320,98),"CLOUD LIBRARY",font=font(18,True),fill="#66558f",anchor="mm")
    else:
        if act==0:  # a letter found near the garden
            d.rectangle((0,265,640,360),fill=(98,148,103,255))
            d.ellipse((50,90,590,290),fill=(118,172,117,255))
            d.rounded_rectangle((215,135,430,260),radius=10,fill=(255,249,224,255),outline=(105,91,126,255),width=4)
            d.text((322,166),"A KIND NOTE",font=font(19,True),fill="#675b87",anchor="mm")
            d.line((250,197,395,197),fill=(135,126,142,255),width=3)
            d.line((250,220,372,220),fill=(135,126,142,255),width=3)
        elif act==1:  # neighborhood map board
            d.rectangle((0,265,640,360),fill=(100,151,108,255))
            d.rounded_rectangle((100,42,540,280),radius=12,fill=(244,241,217,255),outline=(101,85,111,255),width=7)
            d.line((165,210,250,150,335,204,440,110),fill=(73,154,128,255),width=11)
            for x,y,c in [(165,210,"#db8a91"),(250,150,"#75accd"),(335,204,"#e7ae65"),(440,110,"#829e78")]:
                d.ellipse((x-13,y-13,x+13,y+13),fill=c,outline=(255,255,255,255),width=3)
            d.text((320,72),"HELPFUL ROUTE",font=font(18,True),fill="#65587b",anchor="mm")
        elif act==2:  # community garden
            d.rectangle((0,255,640,360),fill=(86,145,93,255))
            for x in range(50,620,75):
                d.line((x,260,x+30,165),fill=(85,128,79,255),width=8)
                for dy in (180,205,230):
                    d.ellipse((x+10,dy,x+45,dy+24),fill=(83,171,103,255))
            d.rounded_rectangle((250,168,430,265),radius=12,fill=(156,112,76,255),outline=(91,67,58,255),width=4)
            for x,c in [(280,"#d9a56c"),(330,"#b9d9a4"),(380,"#e6c1a4")]:
                d.ellipse((x,187,x+34,220),fill=c)
            d.text((320,112),"COMMUNITY GARDEN",font=font(17,True),fill="white",anchor="mm")
        elif act==3:  # volunteer station
            d.rectangle((0,275,640,360),fill=(92,147,104,255))
            d.rounded_rectangle((85,65,555,255),radius=10,fill=(247,245,228,255),outline=(109,91,121,255),width=5)
            for i,(word,col) in enumerate([("SHARE","#e8c98c"),("TEACH","#a5d9d1"),("CARE","#e9acb8")]):
                x=120+i*145;d.rounded_rectangle((x,113,x+116,205),radius=10,fill=col)
                d.text((x+58,159),word,font=font(14,True),fill="#4d496d",anchor="mm")
            d.text((320,88),"NEIGHBORHOOD TEAM",font=font(18,True),fill="#62577c",anchor="mm")
        else:  # all neighbors connected
            d.rectangle((0,260,640,360),fill=(91,148,102,255))
            d.polygon([(0,235),(0,180),(130,135),(260,185),(410,135),(520,185),(640,140),(640,270)],fill=(90,158,111,255))
            d.line((70,275,575,190),fill=(223,187,131,255),width=15)
            for x,y in [(115,260),(205,240),(310,225),(405,210),(515,190)]:
                d.ellipse((x-15,y-15,x+15,y+15),fill=(248,222,177,255),outline=(255,255,255,255),width=3)
            d.text((320,85),"A COMMUNITY TOGETHER",font=font(18,True),fill="white",anchor="mm")
    return im

def person(draw,x,y,color,name,t,scale=1.0):
    scale=max(.78,min(1.35,float(scale)))
    def u(value):return int(round(value*scale))
    x=int(x);y=int(y)
    stride=u(math.sin(t*5.0)*11)
    arm=u(math.sin(t*4.0)*12)
    # soft ground shadow
    draw.ellipse((x-u(25),y+u(44),x+u(25),y+u(53)),fill=(30,35,55,65))
    # alternating walking legs
    draw.line((x-u(8),y+u(22),x-u(13)+stride,y+u(47)),fill=(54,56,79,255),width=max(2,u(6)))
    draw.line((x+u(8),y+u(22),x+u(13)-stride,y+u(47)),fill=(54,56,79,255),width=max(2,u(6)))
    # body and moving arms
    draw.rounded_rectangle((x-u(16),y-u(12),x+u(16),y+u(29)),radius=u(9),fill=color,outline=(70,61,84,255),width=max(1,u(2)))
    draw.line((x-u(14),y-u(5),x-u(28),y+u(8)+arm),fill=(255,216,181,255),width=max(2,u(6)))
    draw.line((x+u(14),y-u(5),x+u(27),y+u(8)-arm),fill=(255,216,181,255),width=max(2,u(6)))
    # head, hair, eyes, and smile
    draw.ellipse((x-u(14),y-u(45),x+u(14),y-u(16)),fill=(255,218,185,255),outline=(83,62,70,255),width=max(1,u(2)))
    draw.arc((x-u(15),y-u(48),x+u(15),y-u(14)),180,350,fill=(65,48,58,255),width=max(2,u(6)))
    blink=(int(t*1.7)%7)==0
    if blink:
        draw.line((x-u(6),y-u(30),x-u(3),y-u(30)),fill=(55,47,55,255),width=max(1,u(2)))
        draw.line((x+u(3),y-u(30),x+u(6),y-u(30)),fill=(55,47,55,255),width=max(1,u(2)))
    else:
        draw.ellipse((x-u(6),y-u(32),x-u(3),y-u(29)),fill=(55,47,55,255))
        draw.ellipse((x+u(3),y-u(32),x+u(6),y-u(29)),fill=(55,47,55,255))
    draw.arc((x-u(5),y-u(28),x+u(5),y-u(21)),0,170,fill=(151,82,78,255),width=max(1,u(1)))
    draw.text((x,y+u(62)),name,font=font(max(8,u(11)),True),fill="white",anchor="mm",stroke_width=max(1,u(2)),stroke_fill=(48,43,71,255))

def draw_frame(story,act,sec):
    kind=story["kind"]; title=story["title"]; act_title,en,idn,narration=story["acts"][act]
    im=background(kind,act,story["palettes"][act]);d=ImageDraw.Draw(im,"RGBA")
    # Four distinct camera framings repeat within each one-minute act:
    # establishing wide, left medium, right close-up, and group wide.
    shot=int((sec%60)//15)
    shot_zoom=(1.00,1.10,1.23,1.05)[shot]
    zoom=shot_zoom+0.022*(0.5+0.5*math.sin(sec/8.0))+0.008*math.sin(sec*0.7)
    crop_w=max(1,min(W,int(W/zoom)));crop_h=max(1,min(H,int(H/zoom)))
    focus_x=(.50,.36,.64,.50)[shot];focus_y=(.50,.47,.52,.49)[shot]
    drift_x=16*math.sin(sec/7.0)+7*math.sin(sec/2.9)
    drift_y=6*math.cos(sec/8.0)+3*math.sin(sec/3.7)
    cx=int(focus_x*W-crop_w/2+drift_x);cy=int(focus_y*H-crop_h/2+drift_y)
    cx=max(0,min(W-crop_w,cx));cy=max(0,min(H-crop_h,cy))
    im=im.crop((cx,cy,cx+crop_w,cy+crop_h)).resize((W,H),Image.Resampling.BICUBIC)
    d=ImageDraw.Draw(im,"RGBA")
    # Character path changes by act; each character also walks/bobs.
    phase=sec/60.0
    # Four clear camera compositions within every 60-second act.
    if shot==0:
        ax=125+18*math.sin(sec/3);bx=500-18*math.sin(sec/3)
    elif shot==1:
        ax=195+10*math.sin(sec/2);bx=465
    elif shot==2:
        ax=255;bx=420+12*math.sin(sec/2)
    else:
        ax=215+18*math.sin(sec/2);bx=430-18*math.sin(sec/2)
    if kind=="bridge" and act==1:
        ax-=25;bx+=12
    if kind=="music" and act==3:
        ax=235+8*math.sin(sec*1.4);bx=410-8*math.sin(sec*1.4)
    if kind=="library" and act==2:
        ax=225+5*math.sin(sec*1.6);bx=420-5*math.sin(sec*1.6)
    character_scale=(.94,1.04,1.18,1.00)[shot]
    person(d,ax,224,story["people"][0][1],story["people"][0][0],sec+act*.4,character_scale)
    person(d,bx,224,story["people"][1][1],story["people"][1][0],sec+act*.7,character_scale)
    # Act-specific moving action layers.
    if kind=="bridge":
        if act==0:
            d.rounded_rectangle((260,190,380,245),radius=8,fill=(255,249,221,255),outline=(105,88,125,255),width=3)
            d.line((280,225,310,205,345,230,360,211),fill=(73,145,163,255),width=3)
            d.text((320,254),"A NEW IDEA",font=font(10,True),fill="white",anchor="mm")
        elif act==1:
            d.line((210,270,430,270),fill=(137,99,71,255),width=9)
            for j in range(4):
                x=235+j*50
                d.line((x,243,x+28,225),fill=(75,129,157,255),width=5)
            d.text((320,296),"DRAW · MEASURE · PLAN",font=font(10,True),fill="white",anchor="mm")
        elif act==2:
            plank_count=min(10,2+int(sec/4))
            for j in range(plank_count):
                x=205+j*23
                d.rounded_rectangle((x,258,x+18,278),radius=2,fill=(184,130,88,255),outline=(96,67,53,255),width=1)
            hammer_y=172+int(12*math.sin(sec*4))
            d.line((ax+20,182,ax+52,hammer_y),fill=(95,72,65,255),width=7)
            d.rounded_rectangle((ax+47,hammer_y-8,ax+78,hammer_y+1),radius=3,fill=(195,153,105,255))
        elif act==3:
            d.line((165,250,490,250),fill=(176,122,78,255),width=20)
            d.line((165,222,490,222),fill=(137,94,66,255),width=8)
            for x in range(180,490,35):d.line((x,222,x,250),fill=(116,80,62,255),width=4)
            person(d,330,215,"#f3b3a0","Milo",sec+2.1)
        else:
            for j in range(10):
                x=(j*63+int(sec*17))%640;y=105+int(10*math.sin(sec*3+j))
                d.text((x,y),"✦",font=font(18,True),fill=(255,225,144,245))
            d.text((320,295),"WE BUILT IT TOGETHER",font=font(12,True),fill="white",anchor="mm")
    elif kind=="music":
        if act==0:
            d.text((320,95),"A ROOM FULL OF POSSIBILITIES",font=font(12,True),fill="white",anchor="mm")
            for j in range(4):
                x=85+j*135
                d.arc((x,100,x+75,185),180,360,fill=(255,255,255,170),width=4)
        elif act==1:
            for j in range(8):
                x=(80+j*73+int(sec*15))%660;y=85+int(14*math.sin(sec*2+j))
                d.text((x,y),"♪" if j%2 else "♫",font=font(26,True),fill=(255,247,193,235),stroke_width=1,stroke_fill=(121,91,150,180))
            d.text((320,305),"LISTEN TO EVERY NOTE",font=font(10,True),fill="white",anchor="mm")
        elif act==2:
            for j in range(6):
                x=130+j*78;y=120+int(12*math.sin(sec*3+j))
                d.ellipse((x,y,x+18,y+18),fill=(255,230,164,230))
                d.line((x+9,y-15,x+9,y),fill=(255,255,255,180),width=3)
            d.text((320,305),"PRACTICE · LISTEN · REPEAT",font=font(10,True),fill="white",anchor="mm")
        elif act==3:
            for x in (130,320,510):
                d.polygon([(x,25),(x-115,220),(x+115,220)],fill=(255,235,164,34))
            d.text((320,305),"THE SHOW IS STARTING",font=font(11,True),fill="white",anchor="mm")
        else:
            for j in range(10):
                x=(j*67+int(sec*25))%640;y=75+int(30*math.sin(sec*2+j))
                d.text((x,y),"✦" if j%2 else "♪",font=font(22,True),fill=(255,245,179,230))
            d.text((320,305),"MUSIC BRINGS US TOGETHER",font=font(11,True),fill="white",anchor="mm")
    elif kind=="library":
        if act==0:
            cloudx=40+int((sec*12)%520)
            d.ellipse((cloudx,95,cloudx+70,135),fill=(255,255,255,215))
            d.ellipse((cloudx+20,75,cloudx+55,130),fill=(255,255,255,230))
            d.text((320,302),"A STRANGE BOOK APPEARS",font=font(10,True),fill="white",anchor="mm")
        elif act==1:
            bob=int(10*math.sin(sec*2))
            d.rounded_rectangle((265,120+bob,385,220+bob),radius=10,fill=(255,240,172,255),outline=(110,91,148,255),width=4)
            d.line((325,125+bob,325,216+bob),fill=(115,93,145,255),width=3)
            for j in range(8):
                x=(j*80+int(sec*20))%640;y=50+(j*43)%200
                d.text((x,y),"✦",font=font(16,True),fill=(255,245,175,240))
        elif act==2:
            for j in range(5):
                x=150+j*80;y=235+int(7*math.sin(sec*2+j))
                d.ellipse((x-14,y-22,x+14,y+7),fill=(255,218,184,255),outline=(82,66,93,255),width=2)
                d.arc((x-20,y+2,x+20,y+55),180,360,fill=(135+j*8,144,194,255),width=7)
            d.text((320,92),"READING CIRCLE",font=font(12,True),fill="white",anchor="mm")
        elif act==3:
            for j,word in enumerate(["WHO","WHERE","WHAT","WHY"]):
                x=80+j*130
                d.rounded_rectangle((x,115,x+105,180),radius=7,fill=(255,242,190,240),outline=(95,82,129,255),width=2)
                d.text((x+52,148),word,font=font(13,True),fill="#62537f",anchor="mm")
        else:
            for j in range(15):
                x=(j*53+int(sec*23))%640;y=(j*71+int(sec*13))%270
                d.ellipse((x,y,x+5,y+5),fill=(255,246,185,230))
            d.text((320,305),"KEEP EXPLORING",font=font(12,True),fill="white",anchor="mm")
    else:
        if act==0:
            d.rounded_rectangle((265,135,385,230),radius=10,fill=(255,248,220,255),outline=(113,90,121,255),width=3)
            d.text((325,163),"A KIND NOTE",font=font(10,True),fill="#675b87",anchor="mm")
            for y in (188,206):d.line((285,y,365,y),fill=(125,112,137,255),width=2)
        elif act==1:
            d.line((170,225,480,130),fill=(80,160,126,255),width=9)
            for j,(x,y) in enumerate([(180,220),(260,192),(345,166),(465,133)]):
                d.ellipse((x-12,y-12,x+12,y+12),fill=["#dd8f9d","#7aaecf","#e3ad70","#86a17b"][j],outline=(255,255,255,255),width=3)
            d.text((320,95),"MARK THE HELPFUL PLACES",font=font(10,True),fill="white",anchor="mm")
        elif act==2:
            for j in range(8):
                x=110+j*58;y=135+int(12*math.sin(sec*2+j))
                d.ellipse((x,y,x+28,y+20),fill=(105,183,111,255))
            d.text((320,305),"GROW SOMETHING GOOD",font=font(10,True),fill="white",anchor="mm")
        elif act==3:
            for j in range(5):
                x=105+j*105;y=145+int(7*math.sin(sec*2+j))
                d.ellipse((x-11,y-28,x+11,y-6),fill=(255,218,184,255),outline=(88,69,83,255),width=2)
                d.arc((x-18,y-8,x+18,y+44),180,360,fill=(116+j*8,148,179,255),width=7)
            d.text((320,90),"EVERYONE CAN HELP",font=font(12,True),fill="white",anchor="mm")
        else:
            for j in range(8):
                x=(j*83+int(sec*14))%640;y=100+int(18*math.sin(sec*2+j))
                d.text((x,y),"♥",font=font(20,True),fill=(255,160,179,240))
            d.text((320,305),"KINDNESS CONNECTS US",font=font(12,True),fill="white",anchor="mm")
    # Bilingual dialogue captions vary by film theme and act.
    subtitle_variants={
      "bridge":[("Let's listen to every idea.","Mari dengarkan setiap ide."),("A careful plan connects the two sides.","Rencana yang matang menghubungkan dua sisi.")],
      "music":[("Every note has a place.","Setiap nada punya tempat."),("Practice makes the melody stronger.","Latihan membuat melodi semakin baik.")],
      "library":[("A new word opens a new world.","Kata baru membuka dunia baru."),("Read together and share your ideas.","Bacalah bersama dan bagikan idemu.")],
      "kindness":[("A small helpful action can grow.","Tindakan kecil yang membantu dapat berkembang."),("Everyone can make a positive difference.","Semua orang bisa membawa perubahan positif.")]
    }
    line_index=min(2,int(sec/20))
    if line_index==0:
        line_en,line_id=en,idn
    else:
        line_en,line_id=subtitle_variants[kind][(act+line_index-1)%len(subtitle_variants[kind])]
    # Title ribbon
    d.rounded_rectangle((18,14,475,64),radius=12,fill=(26,29,59,218),outline=(255,255,255,120),width=1)
    d.text((32,21),title,font=font(15,True),fill="white")
    d.text((33,44),f"ARDYIL ORIGINAL  ·  ACT {act+1}/5  ·  {act_title.upper()}",font=font(8,True),fill=(199,255,230,255))
    # Bilingual subtitles
    d.rounded_rectangle((16,286,624,350),radius=12,fill=(22,25,49,232),outline=(255,255,255,95),width=1)
    wrapped=wrap(d,line_en,font(12,True),570)
    d.text((31,294),wrapped[0] if wrapped else line_en,font=font(12,True),fill="white")
    idwrapped=wrap(d,line_id,font(10),570)
    d.text((31,319),idwrapped[0] if idwrapped else line_id,font=font(10),fill=(205,255,238,255))
    # Short soft transitions mark the camera cuts every 15 seconds.
    shot_time=sec%15.0
    if shot_time<0.28:
        alpha=int(62*(1-shot_time/0.28))
        d.rectangle((0,0,W,H),fill=(17,20,42,alpha))
    # Fade-to-scene overlay at the beginning of each act.
    if sec<1.4:
        alpha=int(135*(1-sec/1.4));d.rectangle((0,0,W,H),fill=(12,14,32,alpha))
    return im

def make_audio(story,out_path,index):
    n=SR*DURATION
    music=np.zeros(n,dtype=np.float32)
    beat=60.0/(88+index*2);bar=beat*4
    chords=[[130.81,164.81,196.0],[174.61,220.0,261.63],[196.0,246.94,293.66],[110.0,130.81,164.81]]
    progression=[0,1,2,0,3,2,1,0]
    for bi in range(int(math.ceil(DURATION/bar))):
        start=bi*bar;chord=chords[progression[(bi+index)%len(progression)]]
        for ni,freq in enumerate(chord):
            j=int((start+ni*.025)*SR);length=min(int(2.5*SR),n-j)
            if length<=0:continue
            t=np.arange(length,dtype=np.float32)/SR
            tone=np.sin(2*np.pi*freq*t)+.14*np.sin(2*np.pi*freq*2*t)
            music[j:j+length]+=0.045*tone*np.exp(-t*.85)
        for k in range(8):
            freq=chord[k%3]*2
            j=int((start+k*beat/2)*SR);length=min(int(.32*SR),n-j)
            if length<=0:continue
            t=np.arange(length,dtype=np.float32)/SR
            music[j:j+length]+=.022*np.sin(2*np.pi*freq*t)*np.exp(-t*4)
    voice=np.zeros(n,dtype=np.float32)
    if not shutil.which("espeak-ng"):
        raise RuntimeError("espeak-ng is required for offline English narration.")
    for i,act in enumerate(story["acts"]):
        tmp=OUT/f".voice-{story['slug']}-{i}.wav"
        subprocess.run(["espeak-ng","-v","en-us","-s","145","-p","48","-a","165","-w",str(tmp),act[3]],check=True)
        with wave.open(str(tmp),"rb") as w:
            channels=w.getnchannels();rate=w.getframerate();frames=w.readframes(w.getnframes())
        samples=np.frombuffer(frames,dtype="<i2").astype(np.float32)/32768.0
        if channels>1:samples=samples.reshape(-1,channels).mean(axis=1)
        if rate!=SR:
            old=np.arange(len(samples),dtype=np.float32)/rate
            new=np.arange(int(len(samples)*SR/rate),dtype=np.float32)/SR
            samples=np.interp(new,old,samples).astype(np.float32)
        start=int((i*60+3)*SR);end=min(n,start+len(samples))
        if end>start:voice[start:end]+=samples[:end-start]*.78
        tmp.unlink(missing_ok=True)
    combined=np.clip(music*.65+voice,-.95,.95)
    # Soft fade at the very end.
    fade=int(2*SR);combined[-fade:]*=np.linspace(1,0,fade,dtype=np.float32)
    peak=float(np.max(np.abs(combined)))
    rms=float(np.sqrt(np.mean(combined*combined)))
    if peak < 0.05 or rms < 0.0005:
        raise RuntimeError(f"Generated audio is too quiet: peak={peak:.5f}, rms={rms:.5f}")
    print(f"Audio level check for {story['slug']}: peak={peak:.3f}, RMS={rms:.4f}", flush=True)
    stereo=np.clip(np.column_stack((combined,combined))*32767.0,-32768,32767).astype("<i2")
    with wave.open(str(out_path),"wb") as w:
        w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(stereo.tobytes())

def make_poster(story,path):
    im=background(story["kind"],0,story["palettes"][0]);d=ImageDraw.Draw(im,"RGBA")
    person(d,245,220,story["people"][0][1],story["people"][0][0],1.0)
    person(d,405,220,story["people"][1][1],story["people"][1][0],1.8)
    d.rounded_rectangle((20,14,620,58),radius=12,fill=(22,25,49,220))
    d.text((34,24),story["title"],font=font(20,True),fill="white")
    im.resize((960,540),Image.Resampling.LANCZOS).save(path,quality=88,optimize=True)

def render_movie(story,index):
    slug=story["slug"]
    poster=OUT/f"{slug}-poster.jpg";make_poster(story,poster)
    audio=OUT/f".{slug}-audio.wav";make_audio(story,audio,index)
    final=OUT/f"{slug}.mp4"
    cmd=["ffmpeg","-hide_banner","-loglevel","error","-y",
         "-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
         "-i",str(audio),"-vf","scale=1280:720:flags=lanczos,format=yuv420p",
         "-t",str(DURATION),"-r","15","-c:v","libx264","-preset","veryfast",
         "-profile:v","baseline","-level","3.1","-b:v","780k","-maxrate","860k","-bufsize","1720k",
         "-g","30","-keyint_min","30","-sc_threshold","0","-c:a","aac","-b:a","96k",
         "-ar","44100","-ac","2","-movflags","+faststart",str(final)]
    proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    try:
        for act in range(5):
            for frame in range(FPS*60):
                t=frame/FPS
                im=draw_frame(story,act,t)
                proc.stdin.write(im.tobytes())
        proc.stdin.close()
        code=proc.wait()
        if code:raise subprocess.CalledProcessError(code,cmd)
    except Exception:
        try:proc.stdin.close()
        except Exception:pass
        proc.kill()
        raise
    audio.unlink(missing_ok=True)
    print(f"Created {slug}: {final.stat().st_size/1024/1024:.1f} MB",flush=True)
    return final.stat().st_size

if __name__=="__main__":
    total=0
    for i,story in enumerate(STORIES):
        total+=render_movie(story,i)
    print(f"Total animated offline cinema: {total/1024/1024:.1f} MB",flush=True)
