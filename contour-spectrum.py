import graph.domgraph as dg
import cv2 as cv
import random
import numpy as np
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.discriminant_analysis import QuadraticDiscriminantAnalysis, LinearDiscriminantAnalysis
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB, BernoulliNB
import time




def calc_spectrums_from_path(path,size=(32,32),num=8):
    SP = []
    num_files = 0
    beg = time.time()
    for fname in os.listdir(path):
        # print(fname)
        num_files += 1
        im = cv.imread(path + fname)
        # im = cv.blur(im, (4, 4))
        im = cv.resize(im, size)
        imgray = cv.cvtColor(im, cv.COLOR_BGR2GRAY)
        imgray = cv.blur(imgray,(3,3))
        ret, thresh = cv.threshold(imgray, 127, 255, 0)
        contours, hierarchy = cv.findContours(thresh, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
        N = len(contours)

        if N !=2 :
            continue
        print(fname, N)
        l =  -1#random.randint(0, N-1)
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
            # print(spectrum.shape)
            SP.append(spectrum*area/100)
            # SP.append(spectrum)
        except:
            print(f"Bad file {fname}")
            pass
    end = time.time()
    print(f"Время обработки одного файла {(end - beg)/num_files}")
    SP = np.array(SP)
    print(SP.shape)

    return SP

def test_cont_spect_from_path():
        num=36
        size = (90,90)
        need_form_data = False
        fname_data = f"./datasets-npz/birds-airplans-{size}-{num}.npz"
        # fname_data = f"./datasets-npz/quads-circles-{size}-{num}.npz"
        # path_r = "./images/dataset/quads2/"
        # path_c = "./images/dataset/circles2/"
        # path_r = "./images/dataset/airplans/"
        # path_c = "./images/dataset/helicopter/"
        path_r = "./images/dataset/birds/"
        # path_c = "./images/dataset/humans/mens-small/"
        path_c = "./images/dataset/airplans/"
        X_train = None
        Y_train = None
        X_test = None
        Y_test = None
        if need_form_data:
            spectr_r = calc_spectrums_from_path(path_r,size,num)
        # spectr_r = np.reshape(spectr_r,(len(spectr_r),num))
        # print(spectr_r)
            spectr_c = calc_spectrums_from_path(path_c, size, num)
            N_r = len(spectr_r)
            N_c = len(spectr_c)
            N = N_r + N_c
            D = np.zeros((N,num+1),dtype=float)
            D[:N_c,:-1] = spectr_c
            D[:N_c,-1] = 1
            D[N_c:, :-1] = spectr_r
            D[N_c:, -1] = 0
            H = list(D)
            random.shuffle(H)
            D = np.array(H)
            M = 2*N//3
            X_train = D[:M,:-1]
            Y_train = D[:M,-1]
            X_test = D[M:, :-1]
            Y_test = D[M:, -1]
            Y_train = np.asarray(Y_train,int)
            Y_test = np.asarray(Y_test, int)
            # print(X,Y)
            np.savez_compressed(fname_data,X_train=X_train,Y_train=Y_train,
                                X_test=X_test,Y_test=Y_test)
        else:
            data = np.load(fname_data)
            X_train = data["X_train"]
            Y_train = data["Y_train"]
            X_test = data["X_test"]
            Y_test = data["Y_test"]

        svc = QuadraticDiscriminantAnalysis()#DecisionTreeClassifier()#LinearDiscriminantAnalysis()#RandomForestClassifier()#KNeighborsClassifier(n_neighbors=9)
        svc.fit(X_train,Y_train)
        Yp = svc.predict(X_test)
        res = Yp == Y_test
        print(f"Результат = {res.mean()*100}%")



if __name__ == "__main__":
    test_cont_spect_from_path()
