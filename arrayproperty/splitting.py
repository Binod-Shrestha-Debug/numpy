import numpy 
# 1d array splitting
split=numpy.array([1,2,3,4,5,6,7,8,9])
split_arr=numpy.split(split,3)
print(split_arr)#it splits equally with parts

# 2d array splitting with vsplit and hsplit

#horizontal split with column
# split columns
matrix=numpy.array([[1,2,3,4],
                    [5,6,7,8]])
left,right=numpy.hsplit(matrix,2)
print("left:",left)
print("right:",right)

# split vertical with rows
# row split 
top,bottom=numpy.vsplit(matrix,2)
print("top",top)
print("bottom",bottom)