import numpy as np

def entropy_node(y: list[int]) -> float:
    ans,freq,L=0,{},len(y)
    for x in y:
        freq[x]=freq.get(x,0)+1
    for x in freq:
        p_i=freq[x]/L
        ans-=p_i*np.log2(p_i)

    return ans 
            
    


    pass