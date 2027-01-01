// Second count, no relabeling quotient. Insert the fourth symbol in gaps.
// At every gap we precompute the contribution of one insertion using pairs
// entirely to its left, straddling the gap, or entirely to its right.
#include <algorithm>
#include <array>
#include <iostream>
#include <set>
#include <string>
using namespace std;
using V=array<int,18>;
V gaps[18];
bool used[256];
long long checked,solutions;
long long choose(int n,int k){return k?choose(n-1,k-1)*n/k:1;}

void insertions(int start,int n,int left,const V& sums){
    if(left==1){
        for(int g=start;g<=n;g++){
            int ids[18],j=0;
            for(;j<18;++j){
                int u=sums[j]+gaps[g][j];
                if(used[u]) break;
                used[u]=true;ids[j]=u;
            }
            if(j==18) ++solutions;
            while(j) used[ids[--j]]=false;
            ++checked;
        }
        return;
    }
    for(int g=start;g<=n;++g){
        V next;
        for(int j=0;j<18;++j)next[j]=sums[j]+gaps[g][j];
        insertions(g,n,left-1,next);
    }
}
void project(int a,int b,int c,int d){
    string w=string(a,'0')+string(b,'1')+string(c,'2');
    int n=w.size();
    long long before=checked,skipped=0,block=choose(n+d,d);
    do{
        // Count the six possible orders by choosing their middle position.
        int l[3]={},r[]={a,b,c},cnt[6]={};
        for(char v:w){
            int j=v-'0',i=(j+1)%3,k=(j+2)%3;
            --r[j];
            cnt[2*j]+=l[i]*r[k];
            cnt[2*j+1]+=l[k]*r[i];
            ++l[j];
        }
        if(set<int>(cnt,cnt+6).size()<6){skipped+=block;continue;}
        for(int v:cnt)used[v]=true;
        for(int g=0;g<=n;++g){
            V& q=gaps[g];q.fill(0);
            for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(w[i]!=w[j]){
                int h=w[i]-'0',k=w[j]-'0';
                int pair_id=2*h+(k>h?k-1:k);
                q[3*pair_id+(i<g)+(j<g)]++;
            }
        }
        insertions(0,n,d,V{});
        for(int v:cnt)used[v]=false;
    }while(next_permutation(w.begin(),w.end()));
    long long expected=choose(n+d,d)*choose(n,a)*choose(n-a,b);
    if(skipped+checked-before!=expected) throw 1;
    cout<<d<<a<<b<<c<<" projected out "<<skipped<<" evaluated "<<checked-before
        <<" full "<<expected<<endl;
}
int main(){
    project(3,5,6,3);
    project(4,4,6,3);
    project(4,5,5,3);
    project(4,4,5,4);
    cout<<"candidates after projection "<<checked<<" hits "<<solutions<<endl;
}
