import graph.domgraph as dg
import cv2 as cv
import random
import numpy as np
import os
from sklearn.svm import SVC
import time


def calc_spectrums_from_path(path,size=(32,32),num=8):
    SP = []
    num_files = 0
    beg = time.time()
    for fname in os.listdir(path):
        # print(fname)
        num_files += 1
        im = cv.imread(path + fname)
        im = cv.resize(im, size)
        imgray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
        ret, thresh = cv.threshold(imgray, 127, 255, 0)
        contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
        l = -1  # random.randint(0, N-1)
        contour = contours[l]
        area = cv.contourArea(contour)
        # print(area)
        contour = np.reshape(contour, (len(contour), 2))
        contour_closed = np.zeros((len(contour) + 1, 2), dtype=int)
        contour_closed[:-1] = contour
        contour_closed[-1] = contour[0]
        _, Bnd = dg.DomGraph.BoundsFromContour(contour_closed)
        gr = dg.DomGraph(Bnd)
        gr.CalcBoundary()
        LB = gr.BndLaplace(gr.boundary)

        try:
            spectrum=gr.CalcSpectrum(num)
            SP.append(spectrum*area/100)
        except:
            pass
    end = time.time()
    print(f"Время обработки одного файла {(end - beg)/num_files}")
    return np.array(SP)

def test_cont_spect_from_path():
        num=12
        size = (28,28)
        path_r = "./images/dataset/quads/"
        path_c = "./images/dataset/circles/"
        spectr_r = calc_spectrums_from_path(path_r,size,num)
        spectr_c = calc_spectrums_from_path(path_c, size, num)
        N_r = len(spectr_r)
        N_c = len(spectr_c)
        N = N_r + N_c
        D = np.zeros((N,num+1),dtype=float)
        D[:N_c,:-1] = spectr_c
        D[:N_c,-1] = 0
        D[N_c:, :-1] = spectr_r
        D[N_c:, -1] = 1
        D = list(D)
        random.shuffle(D)
        D = np.array(D)
        X = D[:,:-1]
        Y = D[:,-1]
        Y = np.asarray(Y,int)
        # print(X,Y)
        svc = SVC()
        svc.fit(X,Y)
        Yp = svc.predict(X)
        res = Yp == Y
        print(f"Результат = {res.sum()*100/N}%")



if __name__ == "__main__":
    test_cont_spect_from_path()
