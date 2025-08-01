import cv2 

video_cap = cv2.VideoCapture(0)

while True:
    ret, frame = video_cap.read()
    cv2.imshow('Webcam Feed', frame)

    if cv2.waitKey(1) == ord('a'):
        break 

video_cap.release()