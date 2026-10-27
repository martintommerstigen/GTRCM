#include <cuda_runtime.h>
#include <cstdio>
#include <cmath>
#include <cstdlib>
#include <vector>
#include <random>
#include <chrono>
#include "hex_collision_tables.cuh"
#define W 2048
#define H 1024
#define N (W*H)
#define B 256
#define NB (N/B)
#define TMAX 1400
#define SNAP 40
#define NSNAP (TMAX/SNAP+1)
#define PI 3.14159265358979323846
#define KX 16
#define CK(z) do{cudaError_t e=(z);if(e!=cudaSuccess){fprintf(stderr,"CUDA_FAIL %d: %s\n",__LINE__,cudaGetErrorString(e));return 3;}}while(0)
__device__ __forceinline__ unsigned hash_u32(unsigned z){
 z^=z>>16;z*=0x7feb352du;z^=z>>15;z*=0x846ca68bu;z^=z>>16;return z;
}
__device__ __forceinline__ int coin(int edge,int y,int t,int phase){
 unsigned u=(unsigned)edge*0x9e3779b9u^(unsigned)y*0x85ebca6bu
            ^(unsigned)t*0xc2b2ae35u^(unsigned)phase*0x27d4eb2du
            ^0x1234abefu;
 return (int)(hash_u32(u)>>31);
}
__global__ void collide(const unsigned char* src,unsigned char* dst,int mode){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=N)return;
 unsigned x=src[i];
 if(mode==0)dst[i]=COLL_IDENTITY[x];
 else if(mode==1)dst[i]=COLL_MIXED[x];
 else if(mode==2)dst[i]=COLL_REVERSE[x];
 else dst[i]=COLL_SPARSE[x];
}
__global__ void local_pair_exchange(const unsigned char *src,unsigned char *dst,int t,int phase){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=N)return;
 int x=i%W,y=i/W;
 // Even: (0,1),(2,3),... Odd: (W-1,0),(1,2),(3,4),...
 int partner,pair;
 if(phase==0){partner=x^1;pair=x/2;}
 else if(x&1){partner=(x+1)%W;pair=(x-1)/2;}
 else {partner=(x+W-1)%W;pair=(x+W-2)/2% (W/2);}
 dst[i]=coin(pair,y,t,phase)?src[y*W+partner]:src[i];
}
__global__ void readout(const unsigned char *src,const float *cosx,float *out,int snap){
 __shared__ float arr[B],n[B],px[B],py[B];
 int t=threadIdx.x,i=blockIdx.x*blockDim.x+t;
 float rr=0,nn=0,p=0,q=0;
 if(i<N){
    unsigned v=src[i];nn=(float)__popc(v);
    rr=nn*cosx[i%W];
    p=(float)(((int)((v>>0)&1))-((int)((v>>2)&1))-((int)((v>>3)&1))+((int)((v>>5)&1)));
    q=(float)(((int)((v>>1)&1))+((int)((v>>2)&1))-((int)((v>>4)&1))-((int)((v>>5)&1)));
 }
 arr[t]=rr;n[t]=nn;px[t]=p;py[t]=q;
 __syncthreads();
 for(int step=B/2;step>0;step>>=1){
  if(t<step){arr[t]+=arr[t+step];n[t]+=n[t+step];px[t]+=px[t+step];py[t]+=py[t+step];}
  __syncthreads();
 }
 if(t==0){
  int o=(snap*NB+blockIdx.x)*4;
  out[o]=arr[0];out[o+1]=n[0];out[o+2]=px[0];out[o+3]=py[0];
 }
}
int main(){
 std::vector<unsigned char> init(N),compare(N);
 std::vector<float> cosine(W);
 for(int x=0;x<W;x++)cosine[x]=std::cos(2*PI*KX*x/W);
 std::mt19937_64 rg(27027);std::uniform_real_distribution<double> uniform(0.,1.);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
  double p=.34+.10*std::cos(2*PI*KX*x/W);
  unsigned bits=0;for(int j=0;j<6;j++)if(uniform(rg)<p)bits|=1u<<j;
  init[y*W+x]=(unsigned char)bits;
 }
 unsigned char *a,*b,*c;float *dcos,*dres;
 const size_t result_size=(size_t)NSNAP*NB*4u;
 CK(cudaMalloc(&a,N));CK(cudaMalloc(&b,N));CK(cudaMalloc(&c,N));
 CK(cudaMalloc(&dcos,W*sizeof(float)));
 CK(cudaMalloc(&dres,result_size*sizeof(float)));
 CK(cudaMemcpy(dcos,cosine.data(),W*sizeof(float),cudaMemcpyHostToDevice));
 std::vector<float> results(result_size);
 FILE *data=fopen("hex_unbiased_exchange_countermodel.csv","w");
 if(!data)return 2;
 fprintf(data,"collision_mode,step,density_cos_mode,total_number,Px,Py\n");
 const double q=2*PI*KX/W,expected_factor=std::cos(q)*std::cos(q);
 printf("COUNTERMODEL theoretical density Fourier factor per two local pair-swap layers cos(q)^2=%.12f q=%.9f\n",expected_factor,q);
 auto start=std::chrono::steady_clock::now();
 for(int mode=0;mode<4;mode++){
  CK(cudaMemcpy(a,init.data(),N,cudaMemcpyHostToDevice));
  readout<<<NB,B>>>(a,dcos,dres,0);
  for(int t=1;t<=TMAX;t++){
   collide<<<NB,B>>>(a,b,mode);
   local_pair_exchange<<<NB,B>>>(b,c,t,0);
   local_pair_exchange<<<NB,B>>>(c,a,t,1);
   if(t%SNAP==0)readout<<<NB,B>>>(a,dcos,dres,t/SNAP);
  }
  CK(cudaDeviceSynchronize());
  CK(cudaMemcpy(results.data(),dres,result_size*sizeof(float),cudaMemcpyDeviceToHost));
  double m0=0,Px0=0,Py0=0;
  for(int snap=0;snap<NSNAP;snap++){
   double sums[4]={0,0,0,0};
   for(int j=0;j<NB;j++){
    int o=(snap*NB+j)*4;
    for(int z=0;z<4;z++)sums[z]+=results[o+z];
   }
   if(snap==0){m0=sums[1];Px0=sums[2];Py0=sums[3];}
   if(sums[1]!=m0||sums[2]!=Px0||sums[3]!=Py0){
      fprintf(stderr,"COUNTERMODEL conservation failed mode %d snap %d!\n",mode,snap);return 4;
   }
   fprintf(data,"%d,%d,%.9f,%.0f,%.0f,%.0f\n",mode,snap*SNAP,sums[0],sums[1],sums[2],sums[3]);
  }
  // Reverse the exact physically local sequence of COLLISION then even/odd swaps.
  int inverse=mode==1?2:mode==2?1:mode;
  for(int t=TMAX;t>=1;t--){
   local_pair_exchange<<<NB,B>>>(a,c,t,1);
   local_pair_exchange<<<NB,B>>>(c,b,t,0);
   collide<<<NB,B>>>(b,a,inverse);
  }
  CK(cudaDeviceSynchronize());
  CK(cudaMemcpy(compare.data(),a,N,cudaMemcpyDeviceToHost));
  long mismatches=0;
  for(int j=0;j<N;j++)mismatches+=compare[j]!=init[j];
  printf("MODE %d initial_number %.0f Px %.0f Py %.0f FULL_REVERSE_CELL_MISMATCHES %ld\n",mode,m0,Px0,Py0,mismatches);
  if(mismatches) return 5;
 }
 fclose(data);
 auto end=std::chrono::steady_clock::now();
 printf("PASS alternate reversible un-biased local exchange, STEPS=%d N=%d MODELS=4 FULL_FORWARD_BACKWARD_CELL_VISITS=%llu GPU_wall_ms=%.3f\n",
   TMAX,N,(unsigned long long)N*TMAX*4u*2u,
   std::chrono::duration<double,std::milli>(end-start).count());
 cudaFree(a);cudaFree(b);cudaFree(c);cudaFree(dcos);cudaFree(dres);
}
