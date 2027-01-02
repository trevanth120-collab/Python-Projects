import pandas as pd

data = {
    "Name": [
        "Rahul Sharma",
        "Priya Reddy",
        "Arjun Kumar",
        "Sneha Rao",
        "Kiran Patel"
    ],
    "Email": [
        "rahul@example.com",
        "priya@example.com",
        "arjun@example.com",
        "sneha@example.com",
        "kiran@example.com"
    ],
    "Phone": [
        "9876543210",
        "9876543211",
        "9876543212",
        "9876543213",
        "9876543214"
    ]
}

df = pd.DataFrame(data)

df.to_excel("data.xlsx", index=False)

print("Excel file created successfully!")