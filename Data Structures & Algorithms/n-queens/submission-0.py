class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        def backtrack(i, my_arr):
            # print(my_arr)
            if i == n:
                # print(my_arr, n)
                arr2 = []
                for arr in my_arr:
                    re = ""
                    for k in arr:
                        re += k
                    arr2.append(re)
                print(arr2)
                res.append(arr2)
                return

            # for p in range(n):
            for j in range(n):
                if canAddQ(my_arr, i, j):
                    my_arr[i][j] = "Q"
                    backtrack(i+1, my_arr)
                    my_arr[i][j] = "."

            # print(my_arr)
        def canAddQ(my_arr, i,j):
            if my_arr[i][j] == "Q":
                return False


            p = i
            while p < n-1:
                p = p + 1
                if my_arr[p][j] == "Q":
                    return False
            p = i
            while p > 0:
                p -= 1 
                if my_arr[p][j] == "Q":
                    return False

            q = j
            while q < n-1:
                q+=1
                if my_arr[i][q] == "Q":
                    return False
            q = j
            while q > 0:
                q-=1
                if my_arr[i][q] == "Q":
                    return False

            p,q = i,j
            while p > 0 and q > 0:
                p -= 1
                q -= 1
                if my_arr[p][q] == "Q":
                    return False
            p,q = i,j

            while p < n-1 and q < n-1:
                p += 1
                q += 1
                if my_arr[p][q] == "Q":
                    return False
            p,q = i,j
            while q > 0 and p < n-1:
                p += 1
                q -= 1
                if my_arr[p][q] == "Q":
                    return False
            p,q = i,j
            while p > 0 and q < n-1:
                p -= 1
                q += 1
                if my_arr[p][q] == "Q":
                    return False

            return True

        my_arr = []
        for i in range(n):
            arr2 = []
            for j in range(n):
                arr2.append(".")
            my_arr.append(arr2)

        backtrack(0, my_arr)
        # my_arr[1][1] = "Q"

        # print(canAddQ(my_arr, 2, 3))

        return res
