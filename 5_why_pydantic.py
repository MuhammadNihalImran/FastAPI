def insert_into_db(name, age):
    # Simulate inserting data into a database
    print(f"Inserting {name} with age {age} into the database.")
    

# insert_into_db("Alice", 30)
# insert_into_db("Bob", "thirty")  
# This will cause an issue since age should be an integer, but we are passing a string.

# To handle this, but this not raise an error only say the type of function parameters
def insert_into_db(name: str, age: int):
    print(f"Inserting {name} with age {age} into the database.")

insert_into_db("Alice", 30)
insert_into_db("Bob", "thirty")  