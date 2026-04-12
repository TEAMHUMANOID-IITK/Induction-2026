# importing the necessary libraries
import cv2
import numpy as np
import time
cap = cv2.VideoCapture('video.mp4')
cap.set(cv2.CAP_PROP_FPS, 60)

while (cap.isOpened()):

    # Capture frame-by-frame
      ret, frame = cap.read()
      frame = cv2.resize(frame, (540, 380), fx = 0, fy = 0,
                            interpolation = cv2.INTER_CUBIC)
      frame=frame[:280,60:]
      hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
      
      lower_red1 = np.array([0, 120, 70])
      upper_red1 = np.array([10, 255, 255])
      lower_red2 = np.array([170, 120, 70])
      upper_red2 = np.array([180, 255, 255])

      mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
      mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

      red_mask = mask1 + mask2
  
      # Threshold the HSV image to get only blue colors

  
      # Bitwise-AND mask and original image
      res = cv2.bitwise_and(frame,frame, mask=red_mask)

      # cv2_imshow('frame',frame)
      # time.sleep(2)
      edges = cv2.Canny(res,100,200)
      
      # edges = cv2.cvtColor(edges, cv2.COLOR_BGR2GRAY)
      ret, thresh = cv2.threshold(edges, 127, 255, 0)
      contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
      if len(contours) > 0:
    
        largest_contour = max(contours, key=cv2.contourArea)

      
        cv2.drawContours(frame, [largest_contour], -1, (0, 255, 0), 3)
   
      cv2.imshow('res',frame)
      if cv2.waitKey(100) == ord('q'):
        break
 
# When everything done, release the capture
cap.release()
cv2.destroyAllWindows()