// Direct norm branch and bound on 2 * 100003^4 * 100019 * 100043.
// Each column has a signed unit vector, i.e. (v_d+v_2d,v_d-v_2d)/2.
// No assumption on short edges or on allowed winning forms in the search.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <string>
#include <array>
using namespace std;
using Z=__int128;
constexpr int N=20;
Z A[N][N], partial[N][2], best, total;
long long leaves,nodes,optimal;
array<int,N> word;
Z mag(Z x){return x<0?-x:x;}
string decimal(Z x){return x<10?string(1,'0'+int(x)):decimal(x/10)+char('0'+int(x%10));}
Z character(int p,int b,int row,int col){
 Z phi=1,c=1;
 for(int k=0;k<row;k++)phi*=k?p:p-1;
 if(col>b-row+1)return 0;
 for(int k=1;k<col;k++)c*=p;
 if(col)c*=col==b-row+1?-1:p-1;
 return phi*c;
}
Z gain(int a,int x,int y,int c){
 return character(100003,4,a/4,c/4)*character(100019,1,x,c/2%2)*character(100043,1,y,c%2);
}
void search(int col,Z bound){
 ++nodes;
 if(bound<best)return;
 if(col==N){
  ++leaves;
  if(bound>best){best=bound;optimal=0;}
  ++optimal;
  cout<<"retained "<<decimal(best)<<" ";
  for(int x:word)cout<<x;
  cout<<"\n";
  return;
 }
 for(int z=0;z<(col==0?1:4);z++){
  Z next=bound;
  word[col]=z;
  for(int i=0;i<N;i++){
   Z &v=partial[i][z%2],h=z<2?A[i][col]:-A[i][col];
   next-=mag(v)+mag(h)-mag(v+h);
   v+=h;
  }
  search(col+1,next);
  for(int i=0;i<N;i++)partial[i][z%2]-=z<2?A[i][col]:-A[i][col];
 }
}
int main(){
 Z m=1;
 for(int p:{100003,100019,100043}){
  for(int i=2;i*i<=p;i++)assert(p%i);
  for(int k=0;k<(p==100003?4:1);k++)m*=p;
 }
 for(int i=0;i<N;i++)for(int j=0;j<N;j++){
  A[i][j]=gain(i,i/2%2,i%2,j);
  total+=mag(A[i][j]);
 }
 // A lower bound from a single actual input. Prune only strictly below it.
 for(int i=0;i<N;i++)for(int s=0;s<2;s++){
  Z y=0;
  for(int j=0;j<N;j++)if(j/4%2==s)y+=((j/8+j/2%2+j%2)%2?-1:1)*A[i][j];
  best+=mag(y);
 }
 search(0,total);
 cout<<"nodes "<<nodes<<" leaves "<<leaves<<" tied "<<optimal<<" energy "<<decimal(m+best)<<"\n";
}
