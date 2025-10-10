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
#blur = cv.GaussianBlur(img, (9,9),cv.BORDER_DEFAULT)
#cv.imshow('Blur', blur)




#### FUNCTION 3 ####
## Edge Cascading    ---> Trying to find edges present in the image. 
  ## Canny Edge Detector 
canny = cv.Canny(img, 125, 175)
#cv.imshow('Canny Edges : ', canny)


#### FUNCTION 4 #### 
## Dialating the image 

dilated = cv.dilate(canny, )
cv.waitKey(0)