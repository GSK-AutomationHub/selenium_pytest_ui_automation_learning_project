
def test_dynamic_function():
    result = dynamic_function(1,2,3,age=30,sal=100000,city="pune")
    print(result)
    a,b,c = result.get('positional')
    client_age = result.get('keyword')['age']
    print(a,b,client_age)

def dynamic_function(*args, **kwargs):
    return {"positional": args, "keyword": kwargs}

