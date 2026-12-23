#Question 1 
transactions = ["1200", "2500", "invalid", "1800.50", 
"-300"] 
# Answer A 
total = 0 
for value in transactions: 
  if value.isdigit(): 
     total = total + float(value) 
print(total) 

# Question 2
customer_ids = [101, 102, 103, 101, 104, 102, 105, 103] 

#Answer B
duplicates = list(set(customer_ids)) 

#Question 3 
sales = { 
"Laptop": 45000, 
"Mobile": 30000, 
"Tablet": 18000, 
"Monitor": 25000 
}  

average = sum(sales.values()) / len(sales) 
result = { 
product: amount 
for product, amount in sales.items() 
if amount > average 
} 
print(result)







     
     
