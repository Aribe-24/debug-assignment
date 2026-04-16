def clean_database(record_ids):
# Requirement: Remove all odd numbers from the list
     for record_id in record_ids:
      if record_id % 2 != 0:
         record_ids.remove(record_id)
     return record_ids
# Test Case
data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database(data)
print(f"Final List: {cleaned}")
# EXPECTED: [4, 6, 10]
# ACTUAL: [3, 4, 6, 9, 10]



def clean_database_list(record_ids):
    # Requirement: Remove all odd numbers from the list
    even_numbers = []
    for record_id in record_ids:
        if record_id % 2 == 0:
            even_numbers.append(record_id)
    return even_numbers

data = [1, 3, 4, 6, 7, 9, 10]
cleaned = clean_database_list(data)
  
print(f"Final List: {cleaned}")



# Explanation
# The bug occurs because we are removing items from the list
# While doing this ,when an item is removed from the list ,the list shifts,causing the loop to skip some elements
# Using the vs code debugger,when we remove an odd number , the next element was skipped.
# To fix this, I used a list comprehension to create a newlist with only even numbers instead of modifying the original list during iteration.