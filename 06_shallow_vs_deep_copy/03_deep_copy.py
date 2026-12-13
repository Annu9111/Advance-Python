import copy
original = [1,2,3,[1,2],3]

#deep copy
deep= copy.deepcopy(original)
deep[3][1]=0
deep[1]=9
print(deep)
print(id(deep))

#shallow copy
shallow = copy.copy(original)
shallow[3][1]=0
shallow[1]=9
print(shallow)
print(id(shallow))


