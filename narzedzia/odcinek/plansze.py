from sc import *
import subprocess
def karta(wz,y0,y1,l1,l2,out):
    """ta sama plansza co w odcinku Sylwester, podmieniony tytul"""
    im=cv2.imread(wz)
    if l1:
        im[395:760,540:]=im[1000,1000]; q=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(q); Y=(1.0,196/255,0)
        font(c,"Anton",10); k=130/ (-c.text_extents("X")[1]) *10
        tx(c,l1,562,557,k,(244/255,243/255,238/255),1,-1,mx=1290,sp=0); tx(c,l2,562,732,k,Y,1,-1,mx=1290,sp=0)
        b=R.buf(q); im=cv2.add(cv2.multiply(im,255-cv2.merge([b[:,:,3]]*3),scale=1/255),b[:,:,:3].copy())
    cv2.imwrite(out,im)
karta('/home/claude/sylwester/intro.png',0,0,"XANAX MIAŁ BYĆ","NA 4 TYGODNIE",'intro.png')
