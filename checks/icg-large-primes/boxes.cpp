// Fixed-point upper bounds, units 10^-8.
#include <algorithm>
#include <array>
#include <iostream>
#include <cmath>
#include <cassert>
using namespace std;
using Z=long long;
constexpr Z M=100000000;
Z up(Z a,Z b){return (a+b-1)/b;}
Z mul(Z a,Z b){return up(a*b,M);}
Z root(Z x){Z k=sqrt(double(x));while(k*k<x)++k;assert(k*k>=x);return k;}
Z bound(Z x){Z a=M-x;return min(up(a*M,M+3*x),mul(mul(a,a),root(a*M)));}
struct Range{Z l,h;};
Z var(Range x,Range s){
 Z a=max(0LL,x.l-up(s.h,2)),b=x.h-s.l/2;
 Z d=max({0LL,M/2-b,a-M/2});
 return M/4-d*d/M-s.l/4;
}
Z cost(Range s,Range u,Range v){
 Z z=bound(max(0LL,u.l-s.h))-v.l;
 assert(z>=0);
 return min({s.h,z,
 mul(s.h,z)+up(root(mul(s.h,M-s.l)*min(z,M/4)),2)});
}
Z visits;
void check(array<Range,4> box){
 ++visits;
 auto [u,v,s,t]=box;
 v.h=min({v.h,u.h,bound(u.l)});
 s.h=min(s.h,u.h);t.h=min(t.h,v.h);
 box={u,v,s,t};
 for(auto r:box)if(r.h<r.l)return;
 if(v.l>=31*M/100&&u.h<=36*M/100&&max(s.h,t.h)<=M/50)return;
 Z a=var(u,s),b=var(v,t);
 assert(a>=0&&b>=0);
 if(9*root(a*b)+2*(cost(s,u,v)+cost(t,v,u))<2*M)return;
 int i=0;
 for(int k=1;k<4;k++)if(box[k].h-box[k].l>box[i].h-box[i].l)i=k;
 Z x=box[i].l,y=box[i].h;
 if(y-x<=1){for(auto r:box)cerr<<r.l<<" "<<r.h<<" ";cerr<<endl;abort();}
 box[i].h=(x+y)/2;check(box);
 box[i].l=box[i].h;box[i].h=y;check(box);
}
int main(){
 check({Range{0,99*M/100},Range{0,M},Range{0,M},Range{0,M}});
 cout<<visits<<" boxes passed\n";
}
