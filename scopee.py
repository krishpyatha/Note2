counter = 10

def update_counter():
    global counter  
    print("Initial value of global variable 'counter':", counter)
    
    
    local_message = "This is a local variable."

   
    counter += 5

    
    print("Local variable 'local_message':", local_message)


update_counter()


print("Final value of global variable 'counter':", counter)