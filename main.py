import cv2
import mediapipe as mp
import time
import os#set up
mp_hands=mp.solutions.hands
hands=mp_hands.Hands(max_num_hands=1)
mp_draw=mp.solutions.drawing_utils
cap=cv2.VideoCapture(0)
#folder for the images
save_path="photos"
os.makedirs(save_path,exist_ok=True)
#capture control
last_capture_time=0
capture_delay=2
countdown_active=False
countdown_start=0
countdown_duration=3
#function-count the number of fingers
def count_fingers(hand_landmarks):
    fingers=[]
    tips=[4,8,12,16,20]
    #check the position of the thumb on the left hand
    if hand_landmarks.landmark[4].x<hand_landmarks.landmark[3].x:
        #thumb is open
        fingers.append(1)
    else:
        fingers.append(0)   #hand in a fist 
    #other fingers
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y<hand_landmarks.landmark[tip-2].y:
            #hand is open
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers.count(1)
img_count=0
#main loop
while True:
    success,img=cap.read()
    img=cv2.flip(img,1)
    h,w,_=img.shape
    rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
    #process the image to detect hands
    result=hands.process(rgb)
    text="show palm to capture" 
    if result.multi_hand_landmarks:
        hand=result.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(img,hand,mp_hands.HAND_CONNECTIONS)
        #count the fingers
        fingers=count_fingers(hand)
        if fingers==5:
            filename=os.path.join(save_path,f"photo_{img_count}.png")
            cv2.imwrite(filename,img)
    cv2.putText(img,text,(10,50),cv2.FONT_HERSHEY_PLAIN,1,(255,255,255),4)
    cv2.imshow("Photo App",img)
    if cv2.waitKey(1) &0XFF==ord("q"):
       break
cap.release()
cv2.destroyAllWindows()
                           