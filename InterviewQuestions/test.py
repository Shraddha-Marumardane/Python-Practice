list1 = [105, 103, 101, 104, 102]
maxEl = list1[0]
secodLargest = 0

for i in list1:
    if i > maxEl: 
        maxEl = i
maxEl

for i in list1:
    if (i > secodLargest) & (i < maxEl):
        secodLargest = i

print(secodLargest)
