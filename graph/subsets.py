

class SubsetsGenerator:

    def __init__(self,n):
        self.n = n

    def CreateSubsets(self,k):
        S = [[i] for i in range(self.n)]
        SS = {0:[],1:S}
        for step in range(2,k+1):
            print(step)
            S1 = SS[step-1]
            S2 = []
            for subset in S1:
                last_elem = subset[-1]
                for j in range(last_elem + 1,self.n):
                    new_subset = subset.copy()
                    new_subset.append(j)
                    S2.append(new_subset)
            SS[step] = S2
        return SS

    def GenSubsets(self,k):
        SS = [[]]
        for step in range(1, k + 1):
            # print(step)

            S2 = []
            for subset in SS:
                if len(subset) == 0:
                    last_elem = -1
                else:
                    last_elem = subset[-1]
                for j in range(last_elem + 1, self.n):
                    new_subset = subset.copy()
                    new_subset.append(j)
                    S2.append(new_subset)
            SS = S2
            yield SS

    def GenSubDivisions(self):
        N = self.n

        SD = [i for i in range(N)]
        yield [N]

        for SS in self.GenSubsets(N - 1):


            for ss in SS:
                CSD = []
                CSD.append(ss[0] + 1)
                for i,j in enumerate(ss[:-1]):
                    CSD.append(ss[i + 1] - ss[i])
                if N - ss[-1]-1 > 0:
                    CSD.append(N - ss[-1]-1)
                    yield CSD





