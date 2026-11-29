#!/usr/bin/env python3
"""
Create four original 5-minute bilingual animated English-learning films.
10 fps character animation is rendered at 640x360 and encoded as 720p H.264.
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
    # Soft atmospheric lighting and distant landscape.
    d.ellipse((500,20,590,110),fill=(255,245,205,220))
    for j in range(4):
        x=(j*173+act*41)%710-55;y=65+(j%2)*42
        d.ellipse((x,y,x+92,y+23),fill=(255,255,255,105))
        d.ellipse((x+22,y-14,x+68,y+22),fill=(255,255,255,118))
    if kind=="bridge":
        d.polygon([(0,220),(0,170),(90,132),(180,182),(270,137),(370,184),(465,132),(640,180),(640,280)],fill=(73,145,116,255))
        d.rectangle((0,242,640,360),fill=(69,157,184,255))
        for x,c in [(30,"#f1c08d"),(105,"#f6e4ba"),(490,"#d9d5ff"),(565,"#f3c5d5")]:
            d.rectangle((x,166,x+62,245),fill=c,outline="#5d5578",width=2)
            d.polygon([(x-8,171),(x+31,139),(x+70,171)],fill="#7864a2")
        d.line((0,246,640,246),fill=(194,231,232,160),width=3)
        if act>=1:d.rectangle((0,300,640,360),fill=(62,143,168,255))
    elif kind=="music":
        d.rectangle((0,0,640,280),fill=(255,255,255,22))
        for x in (58,510):
            d.rounded_rectangle((x,55,x+78,183),radius=8,fill=(235,248,255,120),outline=(255,255,255,180),width=3)
            d.line((x+39,55,x+39,183),fill=(255,255,255,180),width=3)
        d.rectangle((0,278,640,360),fill=(101,79,109,255))
        d.rounded_rectangle((80,195,310,286),radius=10,fill=(248,245,255,255),outline=(68,61,89,255),width=4)
        for x in range(91,306,22):d.line((x,201,x,282),fill=(90,82,113,255),width=2)
        for x in (108,151,195,238,281):d.rounded_rectangle((x,198,x+12,242),radius=2,fill=(55,51,76,255))
        d.ellipse((420,227,500,305),fill=(189,123,74,255),outline=(84,57,52,255),width=4)
        d.ellipse((442,250,478,286),fill=(82,54,51,255))
    elif kind=="library":
        d.rectangle((0,260,640,360),fill=(108,91,132,255))
        for x in (25,540):
            d.rounded_rectangle((x,60,x+78,252),radius=9,fill=(100,75,132,230),outline=(255,255,255,160),width=3)
            for yy,c in [(84,"#f4d79d"),(121,"#a8d3d3"),(158,"#edb1a9"),(195,"#b5b4e8")]:
                d.rectangle((x+7,yy,x+70,yy+25),fill=c)
        d.ellipse((225,84,415,228),fill=(255,255,255,90))
        d.rounded_rectangle((240,150,400,270),radius=12,fill=(248,247,255,230),outline=(103,88,145,255),width=4)
        d.polygon([(246,165),(320,180),(320,256),(246,242)],fill=(248,222,164,255))
        d.polygon([(320,180),(393,165),(393,242),(320,256)],fill=(204,229,251,255))
        d.line((320,180,320,256),fill=(116,98,138,255),width=3)
    else:
        d.rectangle((0,270,640,360),fill=(93,148,112,255))
        for x,c in [(30,"#f2c08c"),(120,"#f7e1b7"),(490,"#d9ddfa"),(570,"#f4c8d9")]:
            d.rectangle((x,176,x+55,280),fill=c,outline="#6a5d74",width=3)
            d.polygon([(x-7,180),(x+27,145),(x+62,180)],fill="#826aa1")
        d.rounded_rectangle((208,80,430,245),radius=14,fill=(255,251,224,235),outline=(105,91,125,255),width=4)
        d.text((320,105),"COMMUNITY MAP",font=font(14,True),fill="#5e5582",anchor="mm")
    return im

def person(draw,x,y,color,name,t,scale=1.0):
    x=int(x);y=int(y)
    stride=math.sin(t*5.0)*11
    arm=math.sin(t*4.0)*12
    # shadow
    draw.ellipse((x-25,y+44,x+25,y+53),fill=(30,35,55,65))
    # legs
    draw.line((x-8,y+22,x-13+stride,y+47),fill=(54,56,79,255),width=6)
    draw.line((x+8,y+22,x+13-stride,y+47),fill=(54,56,79,255),width=6)
    # body
    draw.rounded_rectangle((x-16,y-12,x+16,y+29),radius=9,fill=color,outline=(70,61,84,255),width=2)
    # arms move
    draw.line((x-14,y-5,x-28,y+8+arm),fill=(255,216,181,255),width=6)
    draw.line((x+14,y-5,x+27,y+8-arm),fill=(255,216,181,255),width=6)
    # head and hair
    draw.ellipse((x-14,y-45,x+14,y-16),fill=(255,218,185,255),outline=(83,62,70,255),width=2)
    draw.arc((x-15,y-48,x+15,y-14),180,350,fill=(65,48,58,255),width=6)
    draw.ellipse((x-6,y-32,x-3,y-29),fill=(55,47,55,255))
    draw.ellipse((x+3,y-32,x+6,y-29),fill=(55,47,55,255))
    draw.arc((x-5,y-28,x+5,y-21),0,170,fill=(151,82,78,255),width=1)
    draw.text((x,y+62),name,font=font(11,True),fill="white",anchor="mm",stroke_width=2,stroke_fill=(48,43,71,255))

def draw_frame(story,act,sec):
    kind=story["kind"]; title=story["title"]; act_title,en,idn,narration=story["acts"][act]
    im=background(kind,act,story["palettes"][act]);d=ImageDraw.Draw(im,"RGBA")
    # Camera drift and gentle push-in simulate different shot framing.
    zoom=1.0+0.055*(0.5+0.5*math.sin(sec/8.0))
    crop_w=int(W/zoom);crop_h=int(H/zoom)
    cx=int((W-crop_w)/2+18*math.sin(sec/10.0));cy=int((H-crop_h)/2+7*math.cos(sec/8.0))
    im=im.crop((max(0,cx),max(0,cy),max(0,cx)+crop_w,max(0,cy)+crop_h)).resize((W,H),Image.Resampling.BICUBIC)
    d=ImageDraw.Draw(im,"RGBA")
    # Character path changes by act; each character also walks/bobs.
    phase=sec/60.0
    ax=160+60*math.sin(phase*math.pi+act*.6)
    bx=465-55*math.sin(phase*math.pi+act*.6)
    if act>=3:
        ax=230+20*math.sin(sec/4);bx=405-20*math.sin(sec/4)
    person(d,ax,224,story["people"][0][1],story["people"][0][0],sec+act*.4)
    person(d,bx,224,story["people"][1][1],story["people"][1][0],sec+act*.7)
    # Act-specific moving action layers.
    if kind=="bridge":
        d.line((220,270,430,270),fill=(134,89,64,255),width=11)
        plank_count=min(10,1+int(sec/5)+act*2)
        for j in range(plank_count):
            x=228+j*19
            d.rounded_rectangle((x,260,x+15,278),radius=2,fill=(184,130,88,255),outline=(96,67,53,255),width=1)
        hammer_y=172+int(8*math.sin(sec*4))
        d.line((ax+25,180,ax+55,hammer_y),fill=(95,72,65,255),width=7)
        d.rounded_rectangle((ax+49,hammer_y-8,ax+76,hammer_y+1),radius=3,fill=(195,153,105,255))
        if act>=3:
            for j in range(3):d.ellipse((80+j*18,115+int(6*math.sin(sec*2+j)),88+j*18,123+int(6*math.sin(sec*2+j))),fill=(255,238,154,230))
    elif kind=="music":
        for j in range(7):
            x=(80+j*93+int(sec*17))%700-30;y=98+int(20*math.sin(sec*2+j))
            d.text((x,y),"♪" if j%2 else "♫",font=font(24,True),fill=(255,247,193,230),stroke_width=1,stroke_fill=(121,91,150,180))
        bounce=int(5*math.sin(sec*7))
        d.ellipse((430,240+bounce,505,315+bounce),fill=(192,128,74,255),outline=(85,55,52,255),width=4)
        d.ellipse((452,262+bounce,483,294+bounce),fill=(82,55,52,255))
        if act>=3:
            for j in range(4):
                d.arc((60+j*120,80+j%2*15,150+j*120,145+j%2*15),190,350,fill=(255,255,255,160),width=3)
    elif kind=="library":
        cloudx=90+int((sec*15+act*50)%420)
        d.ellipse((cloudx,87,cloudx+65,126),fill=(255,255,255,210))
        d.ellipse((cloudx+17,70,cloudx+53,118),fill=(255,255,255,225))
        angle=math.sin(sec*2.1)*5
        d.rounded_rectangle((270,145+int(7*math.sin(sec*2)),365,210+int(7*math.sin(sec*2))),radius=7,fill=(255,239,171,255),outline=(112,92,145,255),width=3)
        d.line((317,151,317,205),fill=(116,95,141,255),width=2)
        d.arc((288,159,306,188),0,180,fill=(97,115,168,255),width=2)
        for j in range(9):
            x=(j*71+int(sec*21))%650;y=45+(j*37)%180
            d.ellipse((x,y,x+4,y+4),fill=(255,247,181,220))
    else:
        route_end=240+int(min(1,sec/50)*230)
        d.line((248,204,route_end,204),fill=(88,166,126,255),width=7)
        for j in range(4):
            if sec>j*12:
                x=260+j*52;y=204+int(9*math.sin(sec*2+j))
                d.ellipse((x-8,y-8,x+8,y+8),fill=(238,142,156,255),outline=(255,255,255,255),width=2)
        for j in range(3):
            x=80+j*220;y=120+int(8*math.sin(sec*2+j))
            d.text((x,y),"♥",font=font(20,True),fill=(255,151,177,235))
    # Cut/act card and bilingual subtitle change throughout the scene.
    line_index=min(2,int(sec/20))
    dialogues=[
      (en, idn),
      ("Let's keep going and help one another.","Ayo lanjutkan dan saling membantu."),
      ("Small steps can make a big difference.","Langkah kecil bisa membawa perubahan besar.")
    ]
    line_en,line_id=dialogues[line_index]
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
    stereo=np.column_stack((combined,combined)).astype("<i2")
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
         "-profile:v","baseline","-level","3.1","-b:v","620k","-maxrate","680k","-bufsize","1360k",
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
