import csv

data = [
  ['Item', 'Quantity'],
  ['Blender', 2],
  ['Posters', 30],
  ['Shoes', 2]
]
path = 'packing_list.csv'
try:
    with open(path,'r',encoding='utf8'):
        read_csv = csv.reader(file)
        for item in read_csv:
            print(item)
except FileNotFoundError:
    print("Packing list not found. Creating a new one")
    with open(path,'w',newline='') as file:
        csv_write = csv.writer(file)
        csv_write.writerows(data)
