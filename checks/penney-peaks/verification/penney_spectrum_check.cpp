// Independent edge enumeration for the limiting signed spectrum.
// Build g++ -O3 -std=c++17 penney_spectrum_check.cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using Z = int64_t;
struct Range {Z value; int first,last;};
int main(){
    constexpr int K=15,N=1<<K;
    vector<Z> weight(6*N);
    for(int left=1;left<N;++left){
        int s=K-1-(31-__builtin_clz(left));
        int prefix[K+1];
        for(int i=1;i<=K;++i) prefix[i]=left>>(K-i);
        for(int right=1;right<N;++right){
            int t=__builtin_ctz(right);
            int d=(2<<t)-2-(2<<s);
            // subtract ALL short borders, even pure ones
            for(int i=1;i<=K;++i)
                d-=(prefix[i]==(right&((1<<i)-1)))<<i;
            ++weight[3*N+d];
        }
    }
    map<int,Z> jumps;
    for(int d=-3*N;d<3*N;++d) if(d&&weight[3*N+d])
        for(int a=0;a<K;a++)
            jumps[abs(d)<<a]+=(d>0?1:-1)*weight[3*N+d]*(N>>a);
    // Two largest distinct positive sums ending at each point.
    Range best[2]{},ending[2]{};
    for(auto [d,w]:jumps) {
        Range row[3]={{w,d,d},{-1000000000000000LL,0,0},{-1000000000000000LL,0,0}};
        for(int i=0;i<2;++i)if(ending[i].first)
            row[i+1]={ending[i].value+w,ending[i].first,d};
        auto cmp=[](const Range &a,const Range &b){return a.value>b.value;};
        sort(row,row+3,cmp);
        ending[0]=row[0]; ending[1]=row[1];
        for(auto r:ending)if(r.first) {
            if(cmp(r,best[0])) {best[1]=best[0]; best[0]=r;}
            else if(cmp(r,best[1])) best[1]=r;
        }
    }
    const Z scale=Z(N)*N*N;
    for(auto r:best) cout<<r.first<<" "<<r.last<<" "<<r.value<<"/"<<scale<<"\n";
    assert(best[0].first==56&&best[0].last==60);
    assert(best[0].value-best[1].value>10*scale/N);
}
