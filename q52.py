# Given an array of integers and a target sum, return the indices 
# of the two numbers that add up to the target.

def two_sum(nums: list[int], target: int) -> list[int]:
    seen = {}  # Stores {number: index}
    
    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
            
        seen[num] = i
        
    return []

# Example Usage
numbers = [2, 7, 11, 15]
target_val = 9
print(two_sum(numbers, target_val))  # Output: [0, 1] (Because 2 + 7 = 9)