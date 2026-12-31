// Axisymmetric sine-Gordon test field on Doran slices. Compiled by run.py.
// q = field, p = normal derivative, u = radial derivative.
#include <cmath>
#include <vector>
#include <iostream>
#include <iomanip>
#include <algorithm>
#include <stdexcept>
using namespace std;
struct State { double q,p,u; };
State operator+(State a,State b){return {a.q+b.q,a.p+b.p,a.u+b.u};}
State operator-(State a,State b){return {a.q-b.q,a.p-b.p,a.u-b.u};}
State operator*(double k,State a){return {k*a.q,k*a.p,k*a.u};}
using Grid=vector<State>;
constexpr double mu=100;
int main(){
    int n,m,flat,linear,steps,number;
    double a,lower;
    if(!(cin>>n>>m>>a>>flat>>linear>>lower>>steps>>number)) return 1;
    const int nr=lround((1.85-lower)*n)+1, N=nr*m;
    double dt=.25/n;
    vector<double> nodes(m),ang(m*m),h(N),beta(N),sigma(N);
    for(auto& x:nodes)cin>>x;
    for(auto& x:ang)cin>>x;
    Grid y(N),flux(N),k1(N),k2(N),k3(N),k4(N),tmp(N);
    for(int i=0;i<nr;i++)for(int j=0;j<m;j++){
        int l=i*m+j;
        double r=lower+double(i)/n,s=r*r+a*a*nodes[j]*nodes[j];
        sigma[l]=(flat==1)?1:s;
        beta[l]=flat?0:sqrt(r*(r*r+a*a))/s;
        h[l]=flat?1:(r*r+a*a-r)/s+beta[l]*beta[l];
    }
    // Each seed starts at a zero of the field. sign controls its initial phase.
    for(int z=0;z<number;z++){
        double center,omega,sign;
        cin>>center>>omega>>sign;
        double k=mu*sqrt(1-omega*omega);
        for(int l=0;l<N;l++){
            double r=lower+double(l/m)/n;
            y[l].p+=sign*4*k/cosh(k*(r-center));
        }
    }
    if(!cin) return 2;
    auto rhs=[&](const Grid &s, Grid& d){
        for(int l=0;l<N;l++){
            double v=s[l].p+beta[l]*s[l].u;
            flux[l]={0,sigma[l]*(h[l]*s[l].u+beta[l]*s[l].p),v};
        }
        for(int i=flat?3:0;i<nr-3;i++)for(int j=0;j<m;j++){
            int l=i*m+j;
            auto f=[&](int k){return flux[l+k*m];};
            auto b=[&](int k){return s[l+k*m];};
            State df,diss{};
            if(i<3){
                // Both characteristics exit towards smaller r here in the BH runs.
                df=(n*.5)*(4*f(1)-3*f(0)-f(2));
            }else{
                df=(n/12.)*(8*(f(1)-f(-1))-(f(2)-f(-2)));
                diss=(1.6*n/64.)*((b(-3)+b(3))-6*(b(-2)+b(2))+15*(b(-1)+b(1))-20*b(0));
            }
            double L=0;
            for(int a0=0;a0<m;a0++) L+=ang[j*m+a0]*s[i*m+a0].q;
            double potential=linear?s[l].q:sin(s[l].q);
            d[l]=State{f(0).u,(df.p+L)/sigma[l]-mu*mu*potential,df.u}+diss;
        }
    };
    cout<<setprecision(13);
    for(int t=0;t<=steps;t++){
        if(t%(n/125)==0){
            for(int i=0;i<nr;i+=n/500)for(int j=0;j<m;j++){
                auto v=y[i*m+j];
                if(!isfinite(v.q+v.p+v.u)) return 3;
                cout.write(reinterpret_cast<const char*>(&v.q),sizeof(double));
                cout.write(reinterpret_cast<const char*>(&v.p),sizeof(double));
                cout.write(reinterpret_cast<const char*>(&v.u),sizeof(double));
            }
        }
        if(t==steps)break;
        rhs(y,k1);
        for(int l=0;l<N;l++)tmp[l]=y[l]+(dt/2)*k1[l];
        rhs(tmp,k2);
        for(int l=0;l<N;l++)tmp[l]=y[l]+(dt/2)*k2[l];
        rhs(tmp,k3);
        for(int l=0;l<N;l++)tmp[l]=y[l]+dt*k3[l];
        rhs(tmp,k4);
        for(int l=0;l<N;l++)y[l]=y[l]+(dt/6)*(k1[l]+2*k2[l]+2*k3[l]+k4[l]);
    }
}
