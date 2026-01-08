import graph.domgraph as dg
from graph.determinant import det
import sympy as sp


def test_domgraph():
    bounds = [[[1,2],[4,5]],
              [[0,5]],
              [[0,5]],
              [[0,1],[3,5]]]
    bounds2 = [[[1,5]],
              [[1,4]],
              [[0,3]],
               [[0,3]],
               [[0,1]]]
    gr = dg.DomGraph(bounds)

    print(gr.V)
    print(gr.E,len(gr.E))

def test_calcboundary():
    bounds2 = [[[1, 5]],
               [[1, 4]],
               [[0, 3]],
               [[0, 3]],
               [[0, 1]]]
    bounds3 = [[[23, 25]],
               [[22, 25]],
               [[21, 24]],
               [[19, 23]],
               [[8, 9], [14, 18], [22]],
               [[7, 13], [21]],
               [[8, 17], [16, 17], [20]],
               [[9, 17], [17, 19]], [[16, 19]], [[16, 18]], [[15, 18]], [[15, 17]]]
    gr = dg.DomGraph(bounds2)

    print(gr.V)
    print(gr.E, len(gr.E))
    gr.CalcBoundary()
    print(gr.boundary)
    LB = gr.BndLaplace(gr.boundary)
    print(LB)
    print(det(LB))
    AB = gr.BndAdj()
    print(AB)
    print(det(AB))
    A = gr.CreateMatrix('mu')
    dt = sp.det(A)
    print(dt)
    print(gr.CalcSpectrum())



if __name__ == "__main__":
    # test_domgraph()
    test_calcboundary()