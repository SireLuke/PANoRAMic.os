"""Learn a finite rational algebra from observations. No plant imports."""
from fractions import Fraction as Q

def terms(word):
    # Multiply the formal contrasts (t - empty) in order.
    result={'':1}
    for t in word:
        nxt={}
        for s,n in result.items():
            nxt[s+t]=nxt.get(s+t,0)+n
            nxt[s]=nxt.get(s,0)-n
        result={s:n for s,n in nxt.items() if n}
    return result


def learn(tokens,read):
    contexts=['']+list(tokens)
    width=len(read(''))
    def column(w):
        # Signature over experimentally observed prefix/suffix contexts.
        weighted=terms(w)
        col=[]
        for l in contexts:
            for r in contexts:
                v=[0]*width
                for s,n in weighted.items():
                    for j,y in enumerate(read(l+s+r)):
                        v[j]+=n*y
                col.extend(v)
        return col
    basis=[]
    echelon=[]
    relations={}
    todo=['']
    for w in todo:
        v=column(w)
        coef={}
        for pivot,row,recipe in echelon:
            x=v[pivot]
            if x:
                for j,r in row.items():
                    v[j]-=x*r
                for term,c in recipe.items():
                    coef[term]=coef.get(term,0)+x*c
        pos=next((j for j,a in enumerate(v) if a),None)
        if pos is None:
            relations[w]={a:b for a,b in coef.items() if b}
            continue
        pivot=Q(v[pos])
        row={j:p/pivot for j,p in enumerate(v) if p}
        recipe={w:1/pivot}
        recipe.update({a:-b/pivot for a,b in coef.items() if b})
        echelon.append((pos,row,recipe))
        basis.append(w)
        relations[w]={w:Q(1)}
        todo.extend(w+t for t in tokens)
    features={w:tuple(sum(n*read(s)[j] for s,n in terms(w).items()) for j in range(width))
              for w in basis}
    return basis,relations,features


def predict(language,word):
    basis,rules,features=language
    current={'':1}
    for t in word:
        future=current.copy()
        for w,value in current.items():
            for u,a in rules[w+t].items():
                future[u]=future.get(u,0)+value*a
        current={u:z for u,z in future.items() if z}
    return tuple(sum(x*features[w][j] for w,x in current.items()) for j in range(len(features[''])))


def render(language):
    basis,rules,features=language
    names={w:'G'+str(i) for i,w in enumerate(basis)}
    out=['# Induced symbols','','A token in a definition means its signed contrast against doing nothing. '
         'Products are read left to right. G0 is the identity. The last column gives the three '
         'signed endpoint effects in the empty context.','','| Symbol | Definition | Endpoint vector |','|---|---|---|']
    for w in basis:
        out.append(f"| {names[w]} | {' '.join(w) or 'identity'} | {features[w]} |")
    out+=['','## Right multiplication by a contrast','','| Expression | Reduction |','|---|---|']
    for w,c in rules.items():
        if w:
            rhs=' + '.join(f'{k} {names[x]}' for x,k in c.items()).replace('+ -','− ') or '0'
            out.append(f'| {names[w[:-1]]} × {w[-1]} | {rhs} |')
    return '\n'.join(out)+'\n'
