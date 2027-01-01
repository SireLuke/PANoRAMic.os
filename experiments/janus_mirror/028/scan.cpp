// Second implementation. Direct modular walk over every s in each slice.
// Floating bounds guard near-integers. The Python proof uses exact arithmetic.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <fstream>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using Z=long long;

int boundary(int h,long double step){
    if(!h) return 0;
    long double x=h*step/8;
    assert(fabsl(x-roundl(x))>1e-7L);
    return int(floorl(x));
}

int main(){
    ifstream f("caps.txt");
    struct Row { int i,j,k,expected; };
    vector<Row> rows;
    set<int> primes;
    Row r;
    while(f>>r.i>>r.j>>r.k>>r.expected){
        rows.push_back(r);
        primes.insert({r.i,r.j,r.k});
    }
    assert(primes.size()==15 && rows.size()==455);
    long double width=1,product=1;
    for(int i=1;i<=71;i++) width=width*(654+i)/i;
    for(int p:primes) product*=p;
    Z visits=0,total=0;
    for(auto [p,q,r,expected]:rows){
        // Solve q*t = r*s (mod p) by finding the small lift r+l*p divisible by q.
        Z lift=r;
        while(lift%q) lift+=p;
        int c=int((lift/q)%p);
        long double a=width*p*q/product,b=width*p*r/product;
        int best=0;
        for(int h=0;h<8;h++){
            int l= -boundary(h+1,a),u=boundary(8-h,a);
            int v= -boundary(h+1,b),w=boundary(8-h,b);
            assert(w-v<p);
            int t=int(((Z(c)*l-v)%p+p)%p);
            int hits=0;
            for(int s=l;s<=u;s++){
                hits+=(t<=w-v && s!=0);
                t+=c;
                if(t>=p) t-=p;
            }
            visits+=u-l+1;
            best=max(best,hits);
        }
        assert(best==expected);
        total+=best;
    }
    cout<<rows.size()<<" triples, "<<visits<<" shifts scanned, sum "<<total<<" PASS\n";
}
