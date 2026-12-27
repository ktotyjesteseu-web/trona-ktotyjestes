"""Plansza koncowa Marka (ta z wczesniejszych rolek): logo, tytul odcinka, KTO TY JESTES?, ktotyjestes.eu"""
import re,numpy as np,cv2
from PIL import Image,ImageDraw
from silnik import W,H,FPS,ss,eo,koniec
_s=open('/home/claude/trona-ktotyjestes/narzedzia/rolki/rolki.py').read()
_n={"__file__":"/home/claude/trona-ktotyjestes/narzedzia/rolki/rolki.py"}
_h=_s[:_s.index("os.makedirs")].replace('os.environ["PLIK"]','""').replace('os.environ["FILM"]','""').replace('"fonty")','"/home/claude/fonty")')
exec(_h+_s[_s.index("def font(p, s)"):_s.index("def nakladka")],_n)
TYT={'SY':"Sylwester bez alkoholu – cały plan",'SW':"Najtrudniejszy czas dla uzależnionych",'DE':"Samodzielny detoks – zrób to bezpieczniej",'PR':"Pierwszy rok bez alkoholu – co się zmieni?"}
_c={}
def obraz(k):
    if k not in _c: _n['plansza']({"koniec":TYT[k]},f'/tmp/plansza-{k}.png'); _c[k]=cv2.imread(f'/tmp/plansza-{k}.png')
    return _c[k]
def plansza(k,u,i):
    z=1.03-.03*ss(u,0,.5); im=cv2.warpAffine(obraz(k),np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),borderValue=(11,11,11)); return cv2.convertScaleAbs(im,alpha=ss(u,0,.22))
