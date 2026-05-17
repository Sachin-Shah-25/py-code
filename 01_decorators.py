import time;

# def timer(func):
#     def wrapper(*args,**kwargs):
#         start_time=time.time()
#         result=func(*args,**kwargs)
#         end_time=time.time()
#         print(f"{func.__name__} ran in {end_time-start_time} time")
#         return result
#     return wrapper


# @timer
# def example_function(n):
#     time.sleep(n)

# example_function(2)



# def debug(func):
#     def wrapper(*args,**kwargs):
#        args_value=', '.join(str(arg) for arg in args)
#        kwargs_value=', '.join(f"{k}={v}" for k,v in kwargs.items())
#        print(f"Calling {func.__name__} with args: {args_value}, kwargs: {kwargs_value}")
#        print(f"Calling {func.__name__} with args: {args_value}, kwargs: {kwargs_value}")
#        return func(*args,**kwargs)
        
    
#     return wrapper

# @debug
# def greet(name, greeting="Hello"):
#     return f"{greeting}, {name}!"

# greet("chai",greeting="Hi")
















