from rrf import rrf
from agent_loop import run_agent as run
assert rrf([]) == []
assert rrf([['a','b'],['b','c']])[0][0] == 'b'
assert rrf([['a','a','b']]) == rrf([['a','b']])
assert rrf([['b'],['a']]) == [('a',1/61),('b',1/61)]
assert rrf([['a']],limit=0) == []
for kw in [{'k':0},{'limit':-1}]:
    try: rrf([],**kw)
    except ValueError: pass
    else: raise AssertionError('invalid RRF parameters accepted')

final = lambda h: {'type':'final','text':'ok'}
assert run(final,{},[]) == {'status':'answered','answer':'ok'}
call = {'type':'tool','name':'read','args':{'key':'a'},'call_id':'t1'}
def model(history):
    if not history: return call
    assert history[-1] == {'role':'tool','call_id':'t1','result':'value'}
    return {'type':'final','text':'value'}
def read(args):
    assert args == {'key':'a'}
    return 'value'
assert run(model,{'read':read},[])['answer']=='value'
assert run(lambda h:call,{'read':read},[],2)=={'status':'budget_exhausted'}
try: run(lambda h:call,{},[])
except ValueError: pass
else: raise AssertionError('unknown tool accepted')
try: run(lambda h:{'type':'bad'}, {}, [])
except ValueError: pass
else: raise AssertionError('invalid action accepted')
assert abs(1000000/86400 - 11.574074074074074)<1e-9
assert 20/80==0.25
print('RRF cases passed; Agent loop cases passed; arithmetic passed')
