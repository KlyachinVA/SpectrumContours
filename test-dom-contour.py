import graph.domgraph as dg
import cv2 as cv
import random
import numpy as np


def test_dom_contour():
    im = cv.imread('./images/circs/c7.png')
    im = cv.resize(im,(32,32))
    imgray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
    ret, thresh = cv.threshold(imgray, 127, 255, 0)
    contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
    N = len(contours)
    print(N)
    l = 1#random.randint(0, N-1)
    print(l)
    contour = contours[l]
    contour = np.reshape(contour, (len(contour), 2))
    contour_closed = np.zeros((len(contour)+1, 2),dtype=int)
    contour_closed[:-1] = contour
    contour_closed[-1] = contour[0]
    # print(contour_closed)
    CB,Bnd = dg.DomGraph.BoundsFromContour(contour_closed)
    # print(CB)
    # print(Bnd)

    # color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    # cv.drawContours(im, [contour_closed], 0, color, 1)
    #
    # cv.imshow("with contour",im)
    # cv.waitKey()
    gr = dg.DomGraph(Bnd)

    # print(gr.V)
    # print(gr.E, len(gr.E))
    gr.CalcBoundary()
    # print(gr.boundary)
    LB = gr.BndLaplace(gr.boundary)
    # print(LB)
    # print(det(LB))
    # AB = gr.BndAdj()
    # print(AB)
    # print(det(AB))
    # A = gr.CreateMatrix('mu')
    # dt = sp.det(A)
    # print(dt)
    num = 8
    print(gr.CalcSpectrum(num))


if __name__ == "__main__":
    test_dom_contour()


