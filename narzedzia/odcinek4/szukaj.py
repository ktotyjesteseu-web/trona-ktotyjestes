import subprocess,numpy as np,cv2,mediapipe as mp,json
from mediapipe.tasks import python as P; from mediapipe.tasks.python import vision as V
L=V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=P.BaseOptions(model_asset_path='fl.task'),output_face_blendshapes=True,output_facial_transformation_matrixes=True))
w,h=960,810; p=subprocess.Popen('ffmpeg -v error -threads 2 -ss 203 -to 985 -i film.mp4 -vf "fps=5,crop=1280:1080:360:0,scale=960:810" -f rawvideo -pix_fmt rgb24 -',shell=True,stdout=subprocess.PIPE)
O=[];i=0
while True:
    d=p.stdout.read(w*h*3)
    if len(d)<w*h*3: break
    r=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.frombuffer(d,np.uint8).reshape(h,w,3).copy())); t=203+i/5; i+=1
    if not r.face_landmarks: continue
    b={c.category_name:c.score for c in r.face_blendshapes[0]}; M=r.facial_transformation_matrixes[0][:3,:3]
    yaw=np.degrees(np.arctan2(M[0,2],M[2,2])); pit=np.degrees(np.arcsin(-M[1,2])); rol=np.degrees(np.arctan2(M[1,0],M[1,1]))
    l=np.array([[q.x*w,q.y*h] for q in r.face_landmarks[0]])
    def g(ir,a,b_,u,d_): return (l[ir]-l[a])@(l[b_]-l[a])/np.sum((l[b_]-l[a])**2), np.linalg.norm(l[u]-l[d_])/np.linalg.norm(l[b_]-l[a])
    R=g(468,33,133,159,145); Q=g(473,362,263,386,374)
    O.append([t,yaw,pit,rol,R[0],Q[0],R[1],Q[1],b['jawOpen'],b['mouthSmileLeft']+b['mouthSmileRight'],b['eyeBlinkLeft']+b['eyeBlinkRight'],b['browDownLeft']+b['browDownRight'],b['browInnerUp'],b['mouthPucker']+b['mouthFunnel']])
O=np.array(O); np.save('twarz.npy',O); print(len(O)); print(np.round(np.percentile(O,[5,25,50,75,95],axis=0),2))
