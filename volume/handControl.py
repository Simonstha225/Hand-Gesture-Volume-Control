import cv2
import mediapipe as mp
import pyautogui

cap=cv2.VideoCapture(0)
my_hands=mp.solutions.hands.Hands()
drawing_utils=mp.solutions.drawing_utils
x1=y1=x2=y2=0

while True:
    ret,frame=cap.read() 
    frame=cv2.flip(frame,1)
    frame_height,frame_width,_=frame.shape
    rgb_frame=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    output=my_hands.process(rgb_frame)
    hands=output.multi_hand_landmarks
    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(frame,hand)
            landmarks=hand.landmark
            for id,landmark in enumerate(landmarks):
                x=int(landmark.x*frame_width)
                y=int(landmark.y*frame_height)
                if id == 8:
                    cv2.circle(frame,(x,y),8,(255,0,0),3)
                    x1=x
                    y1=y
                if id ==4:
                    cv2.circle(frame,(x,y),8,(255,0,0),3)
                    x2=x
                    y2=y
                cv2.line(frame,(x1,y1),(x2,y2),(0,255,0),5)
        distance=((x2-x1)**2+(y2-y1)**2)*(0.5)//4
        if distance >30:
            pyautogui.press('volumeup')
        else:
            pyautogui.press('volumedown')
                           
    cv2.imshow("Display hand",frame)
    key=cv2.waitKey(10)
    if key==27:
        break
    
cap.release()
cv2.distroyAllWindows()
