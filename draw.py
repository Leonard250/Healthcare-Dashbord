#how to draw and write on an image using openCV
import numpy as np
import cv2 as cv
blank= np.zeros((500,500))



cv.putText(blank, 'Hello World', (250,250), cv.FONT_HERSHEY_SIMPLEX, 1.0, (0,0,255), 2)

cv.imshow("Blank", blank)
cv.waitKey(0)
cv.destroyAllWindows()

