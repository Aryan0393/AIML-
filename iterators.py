#1
# numbers = [10,20,30,40,50]

# iterator = iter(numbers)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))

#2 
# def generator_num():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5

# numbers = generator_num()
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))
# print(next(numbers))

#3  even number using generator 

# def even_number(numbers):
#     for num in numbers:
#         if num % 2 == 0:
#             yield num
            
            
# my_list = [1,2,3,4,5,6,7,8,9,10]

# for even in even_number(my_list):
#     print(even)

#4
# def batch_generator(dataset,batch_size):
#     for i in range(0,len(dataset),batch_size):
#         yield dataset[i:i+batch_size]
        
# dataset = [1,2,3,4,5,6,7,8,9,10,11,12]

# for batch in batch_generator(dataset ,5):
#     print(batch)

#5 

# def test_decorator(func):
#     def wrapper():
#         print("Function started")
        
#         func()
        
#         print("Function completed")
        
#     return wrapper
# @test_decorator
# def greet():
#     print("Hello Aryan")
#     print("Hello Everyone")
# greet()    

#6

# def test_generator(numbers):
#     for num in numbers:
#         if num > 50:
#             yield num
            
# test_numbers = [101,23,56,78,98,65,50,45]

# for n in test_generator(test_numbers):
#     print("Valid sample:", n)
    
