def test_num():
    # open("test_main.py")
    assert 1==2
def test_str():
    a='aaaaaab'
    b='aaaaaaa'
    assert a==b
def test_list():
    a=[1,2,3,4,5]
    b=[2,4,5,3,1]
    assert a==b
def test_dict():
    a={"1":1,"2":2,"3":3}
    b={"1":2,"2":2,"3":4}
    assert a == b