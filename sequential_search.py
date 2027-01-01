def sequential_search(arr,target):
  for i in range(len(arr)):
    if arr[i]==target:
      return i

  return -1

arr=[10,20,30,40,50,60]
target=30
result=sequential_search(arr,target)

if result!=-1:
  print("element"target,"found at index",result)
else:
  print("element",target,"not found at list")
