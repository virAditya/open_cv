import cv2 as cv
### IMAGE
#img = cv.imread('images\cat.jpg') ## Image is stored as matrix of pixels in the variable "img"
#cv.imshow('Cat', img) 
#cv.waitKey(0)



### VIDEO
#capture = cv.VideoCapture('videos\dog.mp4') ## Two types of inputs --> 0,1,2 if accessing camera feeds , else simple video paths 
## In case of reading videos , we use a while loop and read video frame by frame

#    while True:
#        isTrue, frame = capture.read()
#        cv.imshow('Video', frame)
#
#        if cv.waitKey(20) & 0xFF==ord('d'):
#            break
#capture.release()
#cv.destroyAllWindows()
