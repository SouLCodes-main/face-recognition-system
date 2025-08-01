import cv2 

face_cap = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Initializes the webcam feed
video_cap = cv2.VideoCapture(0)

while True:
    ret, frame = video_cap.read()
    col = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cap.detectMultiScale(col, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30), flags=cv2.CASCADE_SCALE_IMAGE)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

    cv2.imshow('Webcam Feed', frame)

    if cv2.waitKey(1) == ord('a'):
        break 

video_cap.release()