from .graph import Graph
import sympy as sp
import matplotlib.pyplot as plt
import cv2 as cv
import numpy as np

class DomainGraph(Graph):



    def __init__(self,bounds):

        N = 0

        for bnd in bounds:
            b = bnd[0]
            e = bnd[1]

            N += e - b + 1

        self.N = N
        print(f"N={N}")
        V = [i for i in range(N)]
        E = []
        cur_i = 0
        cur_row = 0
        L = len(bounds)
        for bnd in bounds:
            b = bnd[0]
            e = bnd[1]
            for i in range(e - b +1):
                col = b + i
                if cur_row > 0:
                    if col >= bounds[cur_row - 1][0] and col <= bounds[cur_row - 1][1]:
                        above_i = cur_i - i - (bounds[cur_row - 1][1] - col) - 1
                        E.append([cur_i,above_i])
                    if i > 0:
                        E.append([cur_i,cur_i - 1])
                else:
                    if i > 0:
                        E.append([cur_i,cur_i - 1])
                cur_i += 1
            cur_row += 1

        super().__init__(V,E)
        self.bounds = bounds

    def DrawGraph(self,descr):
        self.CalcDegrees()
        bndr = []
        # for i in self.V:
        #     if self.degs[i] < 4:
        #         bnd.append(i)
        #
        # self.boundary = bnd
        X = []
        Y = []
        N = 0
        cur_i = 0
        cur_y = 0
        b = self.bounds[0][0]
        e = self.bounds[0][1]
        for i in range(e - b + 1):
            bndr.append(cur_i)
            # print(bndr)
            X.append(b + i)
            Y.append(cur_y)
            cur_i += 1
        cur_y += 1
        for bnd in self.bounds[1:-1]:
            b = bnd[0]
            e = bnd[1]
            for i in range(e - b + 1):
                X.append(b + i)
                Y.append(cur_y)
            bndr.append(cur_i)
            delta = e - b
            cur_i += delta
            bndr.append(cur_i)
            cur_i += 1
            cur_y += 1

        b = self.bounds[-1][0]
        e = self.bounds[-1][1]
        for i in range(e - b + 1):
            bndr.append(cur_i)
            X.append(b + i)
            Y.append(cur_y)
            cur_i += 1
        self.boundary = bndr
        plt.plot(X,Y,'o',color=(0,0,1))
        X = np.array(X)
        Y = np.array(Y)
        plt.plot(X[self.boundary],Y[self.boundary],'o',color=(1,0,0))

        for e in self.E:
            i = e[0]
            j = e[1]
            plt.plot([X[i],X[j]],[Y[i],Y[j]],'--',color=(0,0,0))

        # plt.show()

        plt.savefig(f"./data/images/graph_{descr}.png")

    def CalcBoundary(self):
        self.CalcDegrees()
        bndr = []
        # for i in self.V:
        #     if self.degs[i] < 4:
        #         bnd.append(i)
        #
        # self.boundary = bnd

        N = 0
        cur_i = 0
        b = self.bounds[0][0]
        e = self.bounds[0][1]
        for i in range(e - b + 1):
            bndr.append(cur_i)
            # print(bndr)
            cur_i += 1

        for bnd in self.bounds[1:-1]:
            b = bnd[0]
            e = bnd[1]
            bndr.append(cur_i)
            delta = e - b
            cur_i += delta
            bndr.append(cur_i)
            cur_i += 1

        b = self.bounds[-1][0]
        e = self.bounds[-1][1]
        for i in range(e - b + 1):
            bndr.append(cur_i)

            cur_i += 1
        self.boundary = bndr


    @staticmethod
    def GetDomain(a):
        a = np.asarray(a,dtype=int)
        print(f"a={a}",type(a))
        bounds = []
        k = 0
        bounds.append([0,a[0] - 1])
        for dl in a:
            if dl != 0:
                bounds.append([-1,dl])
                k+=1
        bounds.append([0,a[k-1] - 1 ])
        print(f"bounds={bounds}")
        return DomainGraph(bounds)

    @staticmethod
    def CalcPolynom(a):

        dom = DomainGraph.GetDomain(a)
        # print(dom.bounds)
        dom.CalcBoundary()
        # print(dom.boundary)
        LB = dom.BndLaplace(dom.boundary)

        A = dom.CreateMatrix('mu')
        # print(A)
        dt = sp.det(A)
        return dt




