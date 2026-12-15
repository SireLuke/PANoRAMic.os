#include <vector>
#include <cstdint>
#include <cassert>
#include <iostream>
#include <immintrin.h>
#include "basis.h"
using namespace std;using U=uint64_t;
constexpr U lanes(int x){U z=0;for(int i=0;i<12;i++)z|=U(x)<<(5*i);return z;}
constexpr U mask=lanes(15),lo=lanes(7),hi=lanes(8);
struct P{U a=0,b=0;P operator+(P p)const{return {(a+p.a)&mask,(b+p.b)&mask};}};
P col[24][17]; P v(int i,int x){return col[i][x+8];}
vector<uint8_t> c[3]={vector<uint8_t>(1<<24),vector<uint8_t>(1<<24),vector<uint8_t>(1<<24)};U n[3]={};
void put(int t,P p){assert(((p.a|p.b)&lo)==0);unsigned j=_pext_u64(p.a,hi)|(_pext_u64(p.b,hi)<<12);assert(c[t][j]<255);++c[t][j];++n[t];}
vector<int>wds;vector<P>signs;
void odd(vector<int> I,int plus,int t){P p;unsigned m=0;for(int i:I){p=p+v(i,-4);m|=1u<<i;}if(plus>=0){p=p+v(plus,4);m|=1u<<plus;}for(int j=0;j<4096;j++){P q=signs[j]+p;if(__builtin_parity(unsigned(wds[j])&m))q.a^=8;put(t,q);}}
int main(){for(int i=0;i<24;i++)for(int x=-8;x<=8;x++){P p;for(int j=0;j<24;j++){U t=unsigned(A[j][i]*x)&15;if(j<12)p.a|=t<<(5*j);else p.b|=t<<(5*(j-12));}col[i][x+8]=p;}
for(int i=0;i<24;i++)for(int j=0;j<24;j++)assert((A[j][i]&1)==(j==0));
int g=0;for(int j:{0,1,5,6,7,9,11})g|=1<<j;for(int m=0;m<4096;m++){int w=0;for(int j=0;j<12;j++)if(m>>j&1)w^=g<<j;w|=__builtin_parity(unsigned(w))<<23;wds.push_back(w);P p;for(int i=0;i<24;i++)p=p+v(i,w>>i&1?-1:1);signs.push_back(p);}
// Even coordinates: scaled magnitude 4 on two/four positions or 8 on one.
for(int i=0;i<24;i++){for(int s:{-8,8})put(2,v(i,s));for(int j=i+1;j<24;j++){for(int s:{-4,4})for(int t:{-4,4})put(0,v(i,s)+v(j,t));for(int k=j+1;k<24;k++)for(int l=k+1;l<24;l++)for(int s:{-4,4})for(int t:{-4,4})for(int u:{-4,4})for(int z:{-4,4})put(2,v(i,s)+v(j,t)+v(k,u)+v(l,z));}}
// Even nonzero Golay support; all magnitude/sign patterns through squared norm 8.
for(int w:wds){int wt=__builtin_popcount(unsigned(w));if(wt!=8&&wt!=12&&wt!=16)continue;vector<int>I,J;for(int i=0;i<24;i++)(w>>i&1?I:J).push_back(i);vector<P>s(1<<wt);for(int i:I)s[0]=s[0]+v(i,2);for(int m=1;m<(1<<wt);m++)s[m]=s[m&(m-1)]+v(I[__builtin_ctz(unsigned(m))],-4);
for(int m=0;m<(int)s.size();m++){bool neg=__builtin_parity(unsigned(m));P p=s[m];if(wt==8){if(!neg){put(0,p);for(int j=0;j<(int)J.size();j++)for(int k=j+1;k<(int)J.size();k++)for(int a:{-4,4})for(int b:{-4,4})put(2,p+v(J[j],a)+v(J[k],b));}else{for(int i:J)for(int a:{-4,4})put(1,p+v(i,a));for(int j=0;j<8;j++)put(2,p+v(I[j],m>>j&1?-4:4));}}if(wt==12){if(!neg)put(1,p);else for(int i:J)for(int a:{-4,4})put(2,p+v(i,a));}if(wt==16&&!neg)put(2,p);}}
cerr<<"even counts "<<n[0]<<' '<<n[1]<<' '<<n[2]<<'\n';
// Odd coordinates: +/-1 baseline, -3 and +5 modifications, then Golay sign words.
for(int i=0;i<24;i++){odd({i},-1,0);odd({},i,1);for(int j=0;j<24;j++)for(int k=j+1;k<24;k++)if(i!=j&&i!=k)odd({j,k},i,2);for(int j=i+1;j<24;j++)for(int k=j+1;k<24;k++){odd({i,j,k},-1,1);for(int l=k+1;l<24;l++)for(int m=l+1;m<24;m++)odd({i,j,k,l,m},-1,2);}}
cerr<<"full counts "<<n[0]<<' '<<n[1]<<' '<<n[2]<<'\n';assert(n[0]==196560&&n[1]==16773120&&n[2]==398034000);
U N[4]={},C[3][3]={};for(size_t j=0;j<c[0].size();j++){int a=c[0][j],b=c[1][j],d=c[2][j];assert((a==0||a==2)&&(b==0||b==2)&&(d==0||d==48));assert((a>0)+(b>0)+(d>0)==(j!=0));++N[a?1:b?2:d?3:0];U vals[]={U(a),U(b),U(d)};for(int x=0;x<3;x++)for(int y=0;y<3;y++)C[x][y]+=vals[x]*vals[y];}
cout<<"{\n  \"shell_counts\": ["<<n[0]<<", "<<n[1]<<", "<<n[2]<<"],\n  \"residue_counts_by_minimum_norm_0_4_6_8\": ["<<N[0]<<", "<<N[1]<<", "<<N[2]<<", "<<N[3]<<"],\n  \"pair_coefficients_norms_4_6_8\": [";for(int i=0;i<3;i++){if(i)cout<<", ";cout<<"["<<C[i][0]<<", "<<C[i][1]<<", "<<C[i][2]<<"]";}cout<<"]\n}\n";
}
