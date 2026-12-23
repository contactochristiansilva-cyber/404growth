# puntos de la cara por fotograma: <python 3.12 con mediapipe.solutions> sigue_cara.py <clip.mp4> <salida.json>
import cv2,mediapipe as mp,json,sys
try: fm=mp.solutions.face_mesh.FaceMesh(static_image_mode=False,max_num_faces=1,refine_landmarks=False,min_detection_confidence=.4,min_tracking_confidence=.5)
except Exception as e: print('no solutions',e);sys.exit()
c=cv2.VideoCapture(sys.argv[1]);n=0;R=[]
while 1:
  ok,f=c.read()
  if not ok:break
  r=fm.process(f[...,::-1]);h,w=f.shape[:2];R.append([[round(p.x*w,1),round(p.y*h,1)] for p in r.multi_face_landmarks[0].landmark] if r.multi_face_landmarks else None)
print(len(R),sum(x is None for x in R));json.dump(R,open(sys.argv[2],'w'))
