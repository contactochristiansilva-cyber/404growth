import cv2,mediapipe as mp,json,sys
H=mp.solutions.hands.Hands(static_image_mode=False,max_num_hands=2,model_complexity=1,min_detection_confidence=.4,min_tracking_confidence=.4)
v=cv2.VideoCapture('tramo.mp4');o=[];n=0
while 1:
    ok,f=v.read()
    if not ok:break
    r=H.process(cv2.cvtColor(f,cv2.COLOR_BGR2RGB));L=[]
    for h in(r.multi_hand_landmarks or[]):L.append([[round(p.x*1920,1),round(p.y*1080,1)] for p in h.landmark])
    o.append(L);n+=1
json.dump(o,open('track.json','w'));print(n)
