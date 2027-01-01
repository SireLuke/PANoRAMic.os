// Exhaustive length-17 check. Standard C++17, no external libraries.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <string>
using namespace std;
using Counts=array<int,4>;
Counts left_,goal;
int singles[4], pairs_[4][4], triples[4][4][4];
long long leaves,hits;
string tape;

// An ordered subsequence with three different letters occurs <= 5*6*6 times
// at length 17. The stamp array avoids clearing on each visit.
long long seen[256];
bool unique24(){
    for(int i=0;i<4;++i)
        for(int j=0;j<4;++j) if(i!=j)
            for(int k=0;k<4;++k) if(k!=i && k!=j){
                int x=triples[i][j][k];
                if(seen[x]==leaves) return false;
                seen[x]=leaves;
            }
    return true;
}

void visit(int depth){
    if(depth==17){
        ++leaves;
        if(unique24()){
            if(!hits) cout<<"example "<<tape<<'\n';
            ++hits;
        }
        return;
    }
    for(int k=0;k<4;k++){
        if(!left_[k]) continue;
        // Among labels of identical total multiplicity, introduce in order.
        if(k && goal[k]==goal[k-1] && !singles[k-1]) continue;
        --left_[k]; ++singles[k]; tape[depth]=char('a'+k);
        for(int i=0;i<4;i++) if(i!=k){
            for(int j=0;j<4;j++) if(j!=k && i!=j)
                triples[i][j][k]+=pairs_[i][j];
            pairs_[i][k]+=singles[i];
        }
        visit(depth+1);
        for(int i=0;i<4;i++) if(i!=k){
            pairs_[i][k]-=singles[i];
            for(int j=0;j<4;j++) if(j!=k && i!=j)
                triples[i][j][k]-=pairs_[i][j];
        }
        --singles[k]; ++left_[k];
    }
}
long long fact(int n){return n? n*fact(n-1):1;}

int main(){
    tape.resize(17);
    for(int a=1;a<=4;++a) for(int b=a;b<=8;++b)
        for(int c=b;c<=8;++c){
            int d=17-a-b-c;
            if(d<c || a*b*c+a*b*d+a*c*d+b*c*d<276) continue;
            left_=goal={a,b,c,d};
            long long expected=fact(17);
            int run=0,prev=0;
            for(int k:goal){
                run=(k==prev)?run+1:1;
                expected/=fact(k)*run;
                prev=k;
            }
            long long before=leaves,oldhits=hits;
            visit(0);
            if(leaves-before!=expected) return 2;
            cout<<a<<b<<c<<d<<" representatives "<<leaves-before<<" hits "<<hits-oldhits<<endl;
        }
    cout<<"total "<<leaves<<" hits "<<hits<<endl;
}
