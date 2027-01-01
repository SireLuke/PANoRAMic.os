// All ordered pairs of fixed experiments with lengths <= 10 and <= 11.
// Quotient by a common relabeling of all four keys in both words.
#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
struct Tape{string s;array<int,24> v;};
vector<Tape> first,second;
Tape make_tape(const string& w){
    int p[4]={},q[4][4]={},r[4][4][4]={};
    for(char ch:w){
        int z=ch-'a';
        for(int i=0;i<4;++i){
            for(int j=0;j<4;++j)r[i][j][z]+=q[i][j];
            q[i][z]+=p[i];
        }
        ++p[z];
    }
    Tape T{w,{}};
    int n=0;
    for(int i=0;i<4;++i)for(int j=0;j<4;++j)for(int k=0;k<4;++k)
        if(i!=j && j!=k && i!=k) T.v[n++]=r[i][j][k];
    return T;
}
void build(string w,int types){
    if(types==4){
        auto t=make_tape(w);
        if(count(t.v.begin(),t.v.end(),0)<=1){
            if(w.size()<=10)first.push_back(t);
            string names="abcd";
            do{
                string z=w;
                for(char& c:z)c=names[c-'a'];
                second.push_back(make_tape(z));
            }while(next_permutation(names.begin(),names.end()));
        }
    }
    if(w.size()<11)
        for(int k=0;k<min(4,types+1);++k)build(w+char('a'+k),max(types,k+1));
}
bool good(const Tape& A,const Tape& B){
    for(int i=0;i<24;++i){
        if(A.v[i]==0 && B.v[i]==0) return false;
        for(int j=0;j<i;++j)
            if(A.v[i]*B.v[j]==A.v[j]*B.v[i]) return false;
    }
    return true;
}
int main(){
    build("",0);
    cout<<"candidates "<<first.size()<<" x "<<second.size()<<endl;
    long long pairs=0;
    for(const auto& a:first)for(const auto& b:second){
        ++pairs;
        if(good(a,b)){cout<<"success "<<a.s<<" "<<b.s<<endl;return 0;}
    }
    cout<<"tested "<<pairs<<" hits 0"<<endl;
}
