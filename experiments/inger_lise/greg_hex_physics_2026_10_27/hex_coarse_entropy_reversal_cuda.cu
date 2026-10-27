#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <random>
#include <cmath>
#include <algorithm>
#include <chrono>
#include "hex_collision_tables.cuh"
#define W 512
#define H 512
#define N (W*H)
#define B 256
#define BLOCKS ((N+B-1)/B)
#define TMAX 1400
#define PI 3.14159265358979323846
#define CHECK(cmd) {cudaError_t z=cmd; if(z!=cudaSuccess){fprintf(stderr,"FAIL %s %d: %s\n",__FILE__,__LINE__,cudaGetErrorString(z));return 3;}}
__device__ __forceinline__ int wrap(int q,int n){return q<0?q+n:q>=n?q-n:q;}
__global__ void collision(const unsigned char*a,unsigned char*b,int mode){
 int q=blockIdx.x*blockDim.x+threadIdx.x;if(q>=N)return;
 unsigned v=a[q];
 if(mode==0)b[q]=COLL_IDENTITY[v];
 else if(mode==1)b[q]=COLL_MIXED[v];
 else if(mode==2)b[q]=COLL_REVERSE[v];
 else b[q]=COLL_SPARSE[v];
}
__global__ void stream(const unsigned char* a,unsigned char* b){
 int q=blockIdx.x*blockDim.x+threadIdx.x;if(q>=N)return;
 int x=q%W,y=q/W;
 unsigned v=0;
 v|=(a[y*W+wrap(x-1,W)]&1u);
 v|=(a[wrap(y-1,H)*W+x]&2u);
 v|=(a[wrap(y-1,H)*W+wrap(x+1,W)]&4u);
 v|=(a[y*W+wrap(x+1,W)]&8u);
 v|=(a[wrap(y+1,H)*W+x]&16u);
 v|=(a[wrap(y+1,H)*W+wrap(x-1,W)]&32u);
 b[q]=(unsigned char)v;
}
__global__ void unstream(const unsigned char* b,unsigned char* a){
 int q=blockIdx.x*blockDim.x+threadIdx.x;if(q>=N)return;
 int x=q%W,y=q/W;
 unsigned v=0;
 v|=(b[y*W+wrap(x+1,W)]&1u);
 v|=(b[wrap(y+1,H)*W+x]&2u);
 v|=(b[wrap(y+1,H)*W+wrap(x-1,W)]&4u);
 v|=(b[y*W+wrap(x-1,W)]&8u);
 v|=(b[wrap(y-1,H)*W+x]&16u);
 v|=(b[wrap(y-1,H)*W+wrap(x+1,W)]&32u);
 a[q]=(unsigned char)v;
}
double ent(double p){
 if(p<=0 || p>=1)return 0;
 return -p*std::log(p)-(1-p)*std::log(1-p);
}
void calcstats(const std::vector<unsigned char>&state,int mode,int step,FILE *f){
 int c[6][W]={};
 int global[6]={};
 for(int y=0;y<H;++y)
  for(int x=0;x<W;++x){
    unsigned v=state[y*W+x];
    for(int k=0;k<6;k++){int hit=(v>>k)&1u;c[k][x]+=hit;global[k]+=hit;}
  }
 double Hmeso=0,Hmax=0;
 for(int k=0;k<6;k++){
   double globalP=double(global[k])/N;
   Hmax+=W*ent(globalP);
   for(int x=0;x<W;++x)Hmeso+=ent(double(c[k][x])/H);
 }
 int particles=0,Px=0,Py=0;
 for(int k=0;k<6;k++)particles+=global[k];
 Px=global[0]-global[2]-global[3]+global[5];
 Py=global[1]+global[2]-global[4]-global[5];
 fprintf(f,"%d,%d,%d,%d,%d,%.12f,%.12f,%.12f\n",
      mode,step,particles,Px,Py,Hmeso/(6*W),Hmax/(6*W),
      (Hmax-Hmeso)/(6*W));
}
int main(){
 std::vector<unsigned char> init(N),host(N);
 std::mt19937_64 gen(27027);std::uniform_real_distribution<double> unif(0,1);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  double prob=.34+.10*cos(2*PI*4*x/W);unsigned v=0;
  for(int i=0;i<6;i++)if(unif(gen)<prob)v|=1u<<i;
  init[y*W+x]=(unsigned char)v;
 }
 unsigned char *a=0,*b=0,*c=0;
 CHECK(cudaMalloc(&a,N)); CHECK(cudaMalloc(&b,N));CHECK(cudaMalloc(&c,N));
 FILE *f=fopen("hex_coarse_entropy_and_reversal.csv","w");
 if(!f)return 2;
 fprintf(f,"mode,step,number,px,py,coarse_entropy,homogeneous_upper,entropy_deficit\n");
 int saves[]={0,20,40,80,120,160,240,320,480,700,1000,1400};
 auto start=std::chrono::steady_clock::now();
 for(int mode=0;mode<4;mode++){
  CHECK(cudaMemcpy(a,init.data(),N,cudaMemcpyHostToDevice));
  CHECK(cudaMemcpy(host.data(),a,N,cudaMemcpyDeviceToHost));
  calcstats(host,mode,0,f);
  int cursor=1;
  for(int t=1;t<=TMAX;t++){
    collision<<<BLOCKS,B>>>(a,b,mode);
    stream<<<BLOCKS,B>>>(b,c);
    auto z=a;a=c;c=z;
    if(cursor<int(sizeof(saves)/sizeof(saves[0])) && saves[cursor]==t){
       CHECK(cudaMemcpy(host.data(),a,N,cudaMemcpyDeviceToHost));
       calcstats(host,mode,t,f);
       cursor++;
    }
  }
  int inverseMode=mode==1?2:mode==2?1:mode;
  for(int t=TMAX;t>=1;t--){
     unstream<<<BLOCKS,B>>>(a,b);
     collision<<<BLOCKS,B>>>(b,c,inverseMode);
     auto z=a;a=c;c=z;
  }
  CHECK(cudaDeviceSynchronize());
  CHECK(cudaMemcpy(host.data(),a,N,cudaMemcpyDeviceToHost));
  long mismatches=0;
  for(int q=0;q<N;++q)mismatches+=(host[q]!=init[q]);
  printf("REVERSAL mode=%d steps=%d bit_state_mismatches=%ld of %d\n",mode,TMAX,mismatches,N);
  if(mismatches){puts("BAD REVERSAL");return 7;}
 }
 fclose(f);
 auto stop=std::chrono::steady_clock::now();
 printf("PASS exact reversible 4 models of %d sites, %d steps forward and backward; MODELED_CELL_UPDATES=%llu elapsed_wall_ms=%.3f\n",
       N,TMAX,(unsigned long long)N*TMAX*4ull*2ull,
       std::chrono::duration<double,std::milli>(stop-start).count());
 cudaFree(a);cudaFree(b);cudaFree(c);
}
