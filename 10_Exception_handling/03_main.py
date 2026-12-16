class myerror(Exception):
    pass

def fun(balance):
    if balance < 0:
        raise myerror("this is custom error")
    else:
        print(balance)

fun(-1)

    