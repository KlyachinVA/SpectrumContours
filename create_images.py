import cv2 as cv
import random
import numpy as np

def create_quads_images(path,N,size):


    for i in range(N):
        im = 255*np.ones((size[0], size[1], 3), dtype=np.uint8)
        color = (random.randint(0,64),random.randint(0,64),random.randint(0,64))
        pt1 = (random.randint(0,size[0])//2,random.randint(0,size[1])//2)
        a = random.randint(3*size[0]//8,size[0]//2)
        pt1 = np.array(pt1)
        pt2 = pt1 + a

        cv.rectangle(im,pt1,pt2,color,thickness=-1)
        cv.imwrite(path + f"q{i+1}.png",im)

def create_circles_images(path,N,size):


    for i in range(N):
        im = 255*np.ones((size[0], size[1], 3), dtype=np.uint8)
        color = (random.randint(0,64),random.randint(0,64),random.randint(0,64))
        A = size[0]
        pt1 = (random.randint(3*A//8,5*A//8),
               random.randint(3*A//8,5*A//8))
        a = random.randint(9*A//32,10*A//32)
        pt1 = np.array(pt1)

        cv.circle(im,pt1,a,color,thickness=-1)

        cv.imwrite(path + f"c{i+1}.png",im)

def test_create_quads():
    path = "images/dataset/quads2/"
    N = 100
    size=(128,128)
    create_quads_images(path,N,size)

def test_create_circles():
    path = "images/dataset/circles2/"
    N = 100
    size=(128,128)
    create_circles_images(path,N,size)

if __name__ == "__main__":
    test_create_quads()
    test_create_circles()