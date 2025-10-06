import cv2 as cv
img = cv.imread('images/park.jpg')
cv.imshow('Park', img)

#### FUNCTION 1 ####
## Converting from GreyScale
#gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
#cv.imshow('GrayScaled' , gray)

#cv.waitKey(0)

#### FUNCTION 2 ####
## Blurring an image

## --> Removes noise from image 
blur = cv.GaussianBlur(img, (9,9),cv.BORDER_DEFAULT)
cv.imshow('Blur', blur)

cv.waitKey(0)

