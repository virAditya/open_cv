import cv2 as cv 
import numpy as np

#img = cv.imread('images/cat.jpg')
#cv.imshow('Cat', img)

blank = np.zeros((500, 500,3) ,dtype='uint8')
#cv.imshow('Blank', blank)

## 1. Paint the image a certain color 
blank[:] = 0,255,0
#cv.imshow('Green', blank)

# 2. Paint a certain part of an image with a certain color 
blank[200:300, 300:400] = 0,0,255
#cv.imshow('Red', blank)

# 3. Draw a rectangle 
cv.rectangle(blank, (0,0), (blank.shape[1] // 2, blank.shape[0] // 2), (0,0,255), thickness=3)
#cv.imshow('Rectangle', blank)


# 4. Draw a circle
cv.circle(blank, (blank.shape[1] // 2, blank.shape[0] // 2), 40, (155,0,0), thickness=4)
#cv.imshow('Circle', blank)
#cv.waitKey(0)

# 5. Draw a line 
cv.line(blank, (0,0), (blank.shape[1]//2, blank.shape[0]//2), (255, 0, 0),thickness=10)
#cv.imshow('Line', blank)
#cv.waitKey(0)

# 6. Write text on an image 
cv.putText(blank, 'Hello', (225, 225) , cv.FONT_HERSHEY_TRIPLEX, fontScale=1.0, color=(0, 0, 255), thickness=3)
cv.imshow('Text', blank)
cv.waitKey(0)