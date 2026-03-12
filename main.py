import csv
#row0-id,row1-name,row2-type,row3-user,row4-price

file =open("bidding.csv","r")
reader =csv.reader(file)

data=[]
for row in reader:
    data.append(row)

types=[]
for row in data:
    if row[2] not in types:
        types.append(row[2])

print("Available Types:")
for i in range(len(types)):
    print(i+1,".",types[i],sep="")

choose=int(input("Enter the number of the type you want to see:"))
selected_type = types[choose-1]
print("You selected Type:", selected_type)

names=[]

for row in data:
    if row[2] == selected_type:
        if row[1] not in names:
            names.append(row[1])
print("Available Names:")
for i in range(len(names)):
    print(i+1,".",names[i],sep="")

choose_num=int(input("Enter the number of the Name you want to see highest bid for:"))
selected_name = names[choose_num-1]

high_price=0
high_user=""
for row in data:
    if row[1] == selected_name:
        price = int(row[4].replace("$",""))
        if price > high_price:
            high_price =price 
            high_user=row[3]

print("\nHighest Bid for",selected_name,":")
print("Bidder:", high_user)
print("Amount: $", high_price)

file.close()

