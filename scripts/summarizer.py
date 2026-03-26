import redis
import json

#redis db connection
client = redis.Redis(host='localhost', port=6379, decode_responses=True)
queue_name = "sales_queue"

# 2. Check how many orders are currently waiting in Redis
queue_length = client.llen(queue_name)
print(f"queue is length of {queue_length}.\n")

#summarize after 100 orders
if queue_length >= 100:
    print("100 orders completed, summarizing\n")
    
    summary_data = {}

    for _ in range(100):
        raw_json = client.rpop(queue_name) 
        
        if raw_json:
            order = json.loads(raw_json)
            
            #find json data
            sale_record = order['Sale'][0]
            salesman = sale_record['SalesMan']
            what_sold = sale_record['CustomerAddress']['WhatSold']
            
            # Calculate the revenue for this order
            revenue = what_sold['quantity'] * what_sold['UnitPrice']

            #add revenue to total for each salesperson
            if salesman not in summary_data:
                summary_data[salesman] = {"total_orders": 0, "total_revenue": 0}
            
            summary_data[salesman]["total_orders"] += 1
            summary_data[salesman]["total_revenue"] += revenue

#printing out summary
    print("sales per salesman:\n")
    
    for salesman, stats in summary_data.items():
        print(f"salesman: {salesman}")
        print(f"orders: {stats['total_orders']}")
        print(f"total revenue ${stats['total_revenue']}")
        
#print what is left in the database
    print(f"\nRemaining orders: {client.llen(queue_name)}")

else:
    print(f"not enough orders {queue_length}.")