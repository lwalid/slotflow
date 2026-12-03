from slotflow.lib.operation import somme

def test_somme(a=5, b=10):
    
    assert somme(a,b) == 15