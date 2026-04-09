
import emailing
import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_frame_gau = cv2.GaussianBlur(gray_frame, (21, 21), 0)
    cv2.imshow("Gray Frame", gray_frame)

    if  gray_frame is not None:
        cv2.imshow("Gray Frame", gray_frame)

    delta_frame = cv2.absdiff(gray_frame, gray_frame_gau)
    cv2.imshow("Delta Frame", delta_frame)
    print(delta_frame)

    thresh_frame = cv2.threshold(delta_frame, 25, 255, cv2.THRESH_BINARY)[1]
    dil_frame = cv2.dilate(thresh_frame, None, iterations=2)
    cv2.imshow("My Video", dil_frame)

    contours,check = cv2.findContours(dil_frame,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

    for contours in contours:
        if cv2.contourArea(contours) < 5000: continue
        x, y, w, h = cv2.boundingRect(contours)
        rectangle = cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        if rectangle.any():
            emailing.send_email()
        cv2.drawContours(frame,contours,-1,(0,255,0),3)
    #emailing.send_email()


    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break

    #if cv2.waitKey(1) == ord('q'):
        #break

cap.release()
cv2.destroyAllWindows()