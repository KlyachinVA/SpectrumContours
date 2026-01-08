from .graph import Graph
import scipy as sp
import matplotlib.pyplot as plt
import cv2 as cv
import numpy as np
import math

class DomGraph(Graph):

    def __init__(self,bounds):
        cur_index = 0
        cur_y = 0
        Points = []
        for line in bounds:
            for segments in line:
                b = segments[0]
                e = segments[1]

                for k in range(b,e+1):
                    Points.append((k,cur_y))
                    cur_index += 1
            cur_y += 1
        # self.POints = Points
        self.V = [i for i in range(cur_index)]
        N = len(self.V)
        self.N = N
        E = []
        for i in range(N):
            for j in range(i,N):
                xi = Points[i][0]
                yi = Points[i][1]
                xj = Points[j][0]
                yj = Points[j][1]
                dx = xi - xj
                dy = yi - yj
                if dx*dx + dy*dy == 1:
                    E.append((i,j))
        self.E = E

    def CalcBoundary(self):
        self.CalcDegrees()
        bndr = []
        for i in self.V:
            if self.degs[i] < 4:
                bndr.append(i)

        self.boundary = bndr

    def CalcSpectrum(self,num):
        self.CalcBoundary()
        LB = self.BndLaplace(self.boundary)
        #print(LB)
        v = sp.linalg.eigvals(LB)
        return v.real[:num]

    @staticmethod
    def BoundsFromContour(contour):
        y_min = np.min(contour[:,1])
        y_max = np.max(contour[:,1])
        N = len(contour)
        B = {}
        for k in range(y_min,y_max+1):
            B[k] = []

        CB = {}
        for k in range(y_min, y_max + 1):
            CB[k] = []


        for i in range(N - 1):
            xi,yi = contour[i]
            xi1,yi1 = contour[i+1]
            xmin = min(xi,xi1)
            xmax = max(xi,xi1)
            ymin = min(yi,yi1)
            ymax = max(yi,yi1)

            if yi == yi1 :
                if xmax - xmin > 1:
                    B[yi].append([xmin,xmax])
                else:
                    B[yi].append([xmin])
                    B[yi].append([xmax])

            elif xi == xi1:
                for k in range(ymin,ymax+1):
                    B[k].append([xi])
            elif abs(xi1 - xi) == abs(yi1 - yi):
                m = abs(xi1 - xi)
                if (xi1 - xi) * (yi1 - yi) > 0:
                    for k in range(m):
                        B[ymin + k].append([xmin + k])
                else:
                    for k in range(m):
                        B[ymin + k].append([xmax - k])

        for k in B:
            B[k].sort(key = lambda x : x[0])
        # print(B)
        for k in B:
            m = len(B[k])
            for j in range(m):

                if len(B[k][j]) == 1:
                    if 0 < j < m - 1 and m > 2:
                        a = B[k][j-1][-1]
                        b = B[k][j][0]
                        c = B[k][j+1][0]
                        ll = len(B[k][j-1])
                        lr = len(B[k][j+1])
                        if (b == a and ll==1) or (b == c and lr==1):
                            continue
                    # if j == 0 and m > 1:
                    #     b = B[k][j][0]
                    #     c = B[k][j+1][0]
                    #     if b == c:
                    #         continue
                    # if j == m-1 and m>1:
                    #     a = B[k][j-1][-1]
                    #     b = B[k][j][0]
                    #     if a == b:
                    #          continue


                CB[k].append(B[k][j])


        bounds = []
        for k in CB:
            bounds.append([])
            # print(bounds)
            m = len(CB[k])
            # print(m)
            for i in range(0,m - 1,2):
                e = [CB[k][i][0],CB[k][i+1][-1]]
                # print(e)
                bounds[-1].append(e)
            if m % 2 == 1 and len(CB[k][-1]) > 1:
                bounds[-1].append(CB[k][-1])
        return CB,bounds






