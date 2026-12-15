#include <array>
#include <vector>
#include <set>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <immintrin.h>
#include "basis.h"
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using namespace std; using U=uint64_t; using M=uint32_t;
constexpr M FULL=(1u<<24)-1;
constexpr U lanes(int x){U z=0;for(int i=0;i<12;i++)z|=U(x)<<(5*i);return z;}
constexpr U mask=lanes(15),lo=lanes(7),hi=lanes(8);
struct P{U a=0,b=0;P operator+(P p)const{return {(a+p.a)&mask,(b+p.b)&mask};}};
P col[24][33]; P v(int i,int x){return col[i][x+16];}
int wt(M x){return __builtin_popcount(x);} int idx(M x){return __builtin_ctz(x);}
vector<M> words;vector<uint8_t> code(1<<24);vector<P> base;
vector<uint8_t> c[3]={vector<uint8_t>(1<<24),vector<uint8_t>(1<<24),vector<uint8_t>(1<<24)};
U n[3]={},odd_n[3]={},even_n[3]={},tested=0,rejected=0,direct=0;
U cats[2][6]={};set<array<M,4>> even_keys;set<array<M,2>> odd_keys;
// Every vector is uniquely represented by disjoint magnitude masks and a sign mask.
void emit(P p,const array<M,4>& mag,const array<int,4>& val,M neg,bool odd){
 int norm=0,sum=0;M support=0;for(int j=0;j<4;j++){assert(!(support&mag[j]));support|=mag[j];int k=wt(mag[j]);norm+=k*val[j]*val[j];sum+=(k-2*wt(mag[j]&neg))*val[j];}assert(!(neg&~support));
 bool member=odd?(code[neg^mag[1]]&&(sum-4)%8==0):(code[mag[0]|mag[2]]&&sum%8==0);
 ++tested;assert(member==(((p.a|p.b)&lo)==0));
 if(tested%100003==1){int x[24]={},sq=0;for(int j=0;j<4;j++)for(M z=mag[j];z;z&=z-1){int i=idx(z);x[i]=(neg>>i&1)?-val[j]:val[j];sq+=x[i]*x[i];}assert(sq==norm);P e;bool in=true;for(int j=0;j<24;j++){int a=0;for(int i=0;i<24;i++)a+=A[j][i]*x[i];in&=(a%8==0);U t=unsigned(a)&15;if(j<12)e.a|=t<<(5*j);else e.b|=t<<(5*(j-12));}assert(in==member&&e.a==p.a&&e.b==p.b);++direct;}
 if(!member){++rejected;return;}assert(norm==32||norm==48||norm==64);int t=(norm-32)/16;
 unsigned j=_pext_u64(p.a,hi)|(_pext_u64(p.b,hi)<<12);assert(c[t][j]<255);++c[t][j];++n[t];++(odd?odd_n[t]:even_n[t]);if(odd)++cats[wt(mag[2])][wt(mag[1])];
}
void even(M m2,M m4,M m6,M m8){
 array<M,4> mag={m2,m4,m6,m8};array<int,4> val={2,4,6,8};assert(even_keys.insert(mag).second);
 int pos[24],a[24],k=0;P p;for(int j=0;j<4;j++)for(M z=mag[j];z;z&=z-1){int i=idx(z);pos[k]=i;a[k++]=val[j];p=p+v(i,val[j]);}
 // Gray code visits each sign assignment on the nonzero support once.
 M neg=0;for(M step=0;step<(1u<<k);step++){if(step){int j=idx(step),i=pos[j];neg^=1u<<i;p=p+v(i,(neg>>i&1)?-2*a[j]:2*a[j]);}emit(p,mag,val,neg,false);}
}
void odd(M m3,M m5){
 assert(!(m3&m5));assert(odd_keys.insert({m3,m5}).second);M m1=FULL^(m3|m5);array<M,4> mag={m1,m3,m5,0};array<int,4> val={1,3,5,0};
 // The negative mask is w XOR m3. The corrections are actual signed
 // coordinate differences, not a residue-only sign parity shortcut.
 int p3[5],p5[1],k3=0,k5=0;for(M z=m3;z;z&=z-1)p3[k3++]=idx(z);for(M z=m5;z;z&=z-1)p5[k5++]=idx(z);
 for(size_t j=0;j<words.size();j++){M w=words[j],neg=w^m3;P p=base[j];for(int i=0;i<k3;i++){int a=p3[i];p=p+v(a,(w>>a&1)?4:-4);}for(int i=0;i<k5;i++){int a=p5[i];p=p+v(a,(w>>a&1)?-4:4);}emit(p,mag,val,neg,true);}
}
template<class F>void subsets(M available,int k,M chosen,F&& f){if(!k){f(chosen);return;}while(wt(available)>=k){M bit=available&(-available);available^=bit;subsets(available,k-1,chosen|bit,f);}}
int main(){
 for(int i=0;i<24;i++)for(int x=-16;x<=16;x++){P p;for(int j=0;j<24;j++){U t=unsigned(A[j][i]*x)&15;if(j<12)p.a|=t<<(5*j);else p.b|=t<<(5*(j-12));}col[i][x+16]=p;}
 int g=0;for(int j:{0,1,5,6,7,9,11})g|=1<<j;int weights[25]={};for(int m=0;m<4096;m++){M w=0;for(int j=0;j<12;j++)if(m>>j&1)w^=g<<j;w|=M(wt(w)%2)<<23;assert(!code[w]);code[w]=1;words.push_back(w);++weights[wt(w)];P p;for(int i=0;i<24;i++)p=p+v(i,w>>i&1?-1:1);base.push_back(p);}assert(weights[0]==1&&weights[8]==759&&weights[12]==2576&&weights[16]==759&&weights[24]==1);
 // All even magnitude patterns with Golay support and scaled norm <=64.
 for(int k=1;k<=4;k++)subsets(FULL,k,0,[&](M m){even(0,m,0,0);});subsets(FULL,1,0,[&](M m){even(0,0,0,m);});
 for(M w:words){int k=wt(w);if(k!=8&&k!=12&&k!=16)continue;for(int extra=0;extra<=(64-4*k)/16;extra++)subsets(FULL^w,extra,0,[&](M m){even(w,m,0,0);});if(k==8)subsets(w,1,0,[&](M m){even(w^m,0,m,0);});}
 cerr<<"even counts "<<n[0]<<' '<<n[1]<<' '<<n[2]<<'\n';
 // All odd magnitude patterns, including those rejected by sum condition.
 for(int k5=0;k5<=1;k5++)subsets(FULL,k5,0,[&](M m5){for(int k3=0;k3<=(40-24*k5)/8;k3++)subsets(FULL^m5,k3,0,[&](M m3){odd(m3,m5);});});
 assert(n[0]==196560&&n[1]==16773120&&n[2]==398034000);
 U N[4]={},C[3][3]={};for(size_t j=0;j<c[0].size();j++){int a=c[0][j],b=c[1][j],d=c[2][j];assert((a==0||a==2)&&(b==0||b==2)&&(d==0||d==48));assert((a>0)+(b>0)+(d>0)==(j!=0));++N[a?1:b?2:d?3:0];U vals[]={U(a),U(b),U(d)};for(int x=0;x<3;x++)for(int y=0;y<3;y++)C[x][y]+=vals[x]*vals[y];}
 auto arr=[](const U* a,int k){cout<<'[';for(int j=0;j<k;j++){if(j)cout<<", ";cout<<a[j];}cout<<']';};
 cout<<"{\n  \"shell_counts\": ";arr(n,3);cout<<",\n  \"even_counts\": ";arr(even_n,3);cout<<",\n  \"odd_counts\": ";arr(odd_n,3);cout<<",\n  \"odd_categories_k5_0_k3_0_to_5\": ";arr(cats[0],6);cout<<",\n  \"odd_categories_k5_1_k3_0_to_5\": ";arr(cats[1],6);cout<<",\n  \"candidate_checks\": "<<tested<<",\n  \"membership_rejections\": "<<rejected<<",\n  \"full_integer_sample_checks\": "<<direct<<",\n  \"unique_even_magnitude_patterns\": "<<even_keys.size()<<",\n  \"unique_odd_magnitude_patterns\": "<<odd_keys.size()<<",\n  \"residue_counts_by_minimum_norm_0_4_6_8\": ";arr(N,4);cout<<",\n  \"pair_coefficients_norms_4_6_8\": [";for(int i=0;i<3;i++){if(i)cout<<", ";arr(C[i],3);}cout<<"]\n}\n";
}
