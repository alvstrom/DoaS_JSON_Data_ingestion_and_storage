import random
import redis
import json

client = redis.Redis(host='localhost', port=6379, decode_responses=True)
queue_name = "sales_queue"


def generate_sale():
    
    salesmen = ["Jenny", "Michael", "Sarah", "David", "Emily"]

    sale_data = {
            "Sale": [
                {
                "SalesMan": random.choice(salesmen),
                "CustomerName": {
                    "title": "Mr",
                    "first": "Alexander",
                    "last": "Hart"
                },
                "CustomerAddress": {
                    "street": {
                    "number": 3603,
                    "name": "Henry Street"
                    },
                    "city": "Helsinki",
                    "state": "Uusimaa",
                    "country": "Finland",
                    "postcode": "0088",
                    "coordinates": {
                    "latitude": "-3.7209",
                    "longitude": "-141.2083"
                    },
                    "WhatSold": {
                    "Product": "Keyboard",
                    "quantity": random.randint(1, 5),
                    "UnitPrice": 60
                    }
                },
                "email": "alexander.hart@example.com",
                "Age": 35,
                "DateOfBirth": "29-Feb-1990",
                "phone": "071-989-0175",
                "cell": "081-064-9679"
                }
            ]
        }
    
    return sale_data

print("Starting kafka sim, sending 105 orders")

for i in range(105):
    sale = generate_sale()
    client.lpush(queue_name, json.dumps(sale))


print(f"There is now{client.llen(queue_name)} items in '{queue_name}' queue.")


