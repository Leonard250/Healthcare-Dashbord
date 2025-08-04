import cv2 as cv

def rescale_image(frame, scale=0.25):
    # works for image, video and live videos
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)  
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

def change_res(width, height):
    #works for live videos only
    capture.set(3, width)
    capture.set(4, height)
capture=cv.VideoCapture('videos/video.mp4')
while True:
    isTrue, frame= capture.read()
    rescaled_frame=rescale_image(frame)
    cv.imshow('video', rescaled_frame)
    if cv.waitKey(20) & 0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows()

