def track_calls(func):
    func.count=0
    def wrapper(*args,**kwargs):
        func.count+=1

        func_calls=f"{func.__name__} was called {func.count} times.\n"

        f=open("function_call.txt","a")
        f.write(func_calls)
        f.close()

        return func(*args,**kwargs)
    return wrapper

@track_calls
def add(a=22,b=30):
    return a + b

add(45,40)
add(90,55)
add(29,33)