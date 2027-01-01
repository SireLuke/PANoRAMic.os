"""Export every adjacent crossing with exact finite decimal endpoints."""
from observers import records,grid,count,queue,G


def decimal(t,i):
    v=t*10**6+i*78125
    return f'{v//10**6}.{v%10**6:06d}'


def main():
    print('window_start,local_index,lower_t,upper_t,left_sign,right_sign')
    for t,s,n in records():
        assert count(s,grid(G))==n
        for i in range(G):
            if s[i]!=s[i+1]:
                print(t,i,decimal(t,i),decimal(t,i+1),s[i],s[i+1],sep=',')


if __name__=='__main__':
    main()
