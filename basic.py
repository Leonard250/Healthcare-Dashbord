import cv2 as cv 
import numpy as np 
img= cv.imread('images\high table.png')
# cv.imshow('High Table', img)
# cv.waitKey(0)
# cv.destroyAllWindows()

def rescale_image(frame, scale=0.75):
    # works for image, video and live videos
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)  
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

rescaled_img = rescale_image(img, scale=0.35)
# cv.imshow('Rescaled High Table', rescaled_img)
# cv.waitKey(0)
# cv.destroyAllWindows()

#grayscale the image
gray=cv.cvtColor(rescaled_img, cv.COLOR_BGR2GRAY)
# cv.imshow('Gray High Table', gray)
# cv.waitKey(0)
# cv.destroyAllWindows()

#blur the image
blur=cv.GaussianBlur(rescaled_img, (3,3), cv.BORDER_DEFAULT)
# cv.imshow('Gray High Table', blur)
# cv.waitKey(0)
# cv.destroyAllWindows()

#canny filter
canny_img=cv.Canny(blur, 125, 175)
cv.imshow('Gray High Table', canny_img)
cv.waitKey(0)
cv.destroyAllWindows()

#rotate the image
def rotate(image, angle, scale=1.0):
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    M = cv.getRotationMatrix2D(center, angle, scale)
    rotated = cv.warpAffine(image, M, (w, h))
    return rotated
rotated_img = rotate(rescaled_img, 90)
# cv.imshow('Rotated High Table', rotated_img)
# cv.waitKey(0)
# cv.destroyAllWindows()
#flip the image
flipped_img = cv.flip(rescaled_img, -1)  # 1 for horizontal flip
cv.imshow('Flipped High Table', flipped_img)
cv.waitKey(0)
cv.destroyAllWindows()