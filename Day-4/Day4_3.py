list = ["putku", "noyon", "coco"]
print(list[0])
list[0]="mutki" #using this line we are modified the list
print(list)

#using append() function add element at the end of the list
list.append("toko")
print(list)

#using extend() function to add bunch of element at the end of the list

list.extend(["putki", "putku", "mamma"])
print(list)

#using pop() function to remove a element based on the position

list.pop(0)
print(list)