# return masked string
def maskify(cc):
    new_cc = ("#"*(len(cc)-4))+cc[-4:]
    return new_cc
