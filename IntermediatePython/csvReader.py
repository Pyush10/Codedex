import csv
path = "Bestseller - Sheet1.csv"
max_sales = 0.0
best_selling_book = None

with open(path,'r',encoding='utf8') as file:
    file.readline()
    csv_reader = csv.reader(file)
    for row in csv_reader:
        current_sales = float(row[4])
        if current_sales > max_sales:
            max_sales = current_sales
            best_selling_book = row
            
# Open file for writing
with open("best_seller.csv", "w", newline="") as file:
    csv_writer = csv.writer(file)
    if best_selling_book is not None:
        csv_writer.writerow(best_selling_book)