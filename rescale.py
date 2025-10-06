## We usually resize images and videos to save up on computational load. 

import cv2 as cv

img = cv.imread('images\cat.jpg')

cv.imshow('Cat', img)

cv.waitKey(0)

def changeRes(width, height): ## Works only for LIVE videos 
    capture.set(3, width)   ## 3 refers to Width
    capture.set(4, height)  ## 4 refers to Height

def rescaleFrame(frame, scale = 0.75):
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

capture = cv.VideoCapture('videos\dog.mp4') ## Two types of inputs --> 0,1,2 if accessing camera feeds , else simple video paths 
## In case of reading videos , we use a while loop and read video frame by frame
while True:
    isTrue, frame = capture.read()
    frame_resized = rescaleFrame(frame, 0.20)
    cv.imshow('Video', frame_resized)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows()


