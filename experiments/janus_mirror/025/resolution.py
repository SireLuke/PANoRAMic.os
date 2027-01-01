"""Change permitted subdivision depth at fixed budget. Inspect hidden crossings."""
from observers import records,queue,count,grid,G


def main():
    for t,s,n in records():
        row=[]
        for size in (8,4,2,1):
            ids,seq=queue(s,1,floor=size)
            assert len(ids)==97
            assert count(s,ids)==seq[-1]
            row.append(seq[-1])
        print(t,'minimum cell widths 8 4 2 1',*row)
        if t==10000:
            for size in (2,1):
                ids,seq=queue(s,1,floor=size)
                hidden=[(a,b,count(s,list(range(a,b+1)))) for a,b in zip(ids,ids[1:])
                        if count(s,list(range(a,b+1)))>1]
                print(' width',size,'odd indices', [i for i in ids if i%2], 'hidden',hidden)
                assert hidden==([] if size==2 else [(0,16,3)])
            print(' three crossing indices',[j for j in range(16) if s[j]!=s[j+1]])
    for k in [96,98,147,195]:
        s=next(s for t,s,n in records() if t==1000)
        bad=[(a,b) for a,b in zip(grid(k),grid(k)[1:]) if count(s,list(range(a,b+1)))>1]
        print('1000 intervals',k,'multiple bins',bad)


if __name__=='__main__':
    main()
