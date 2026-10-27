#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstdint>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include "hex_collision_tables.cuh"
#ifndef WIDTH
#define WIDTH 512
#endif
#ifndef HEIGHT
#define HEIGHT 512
#endif
#ifndef STEPS
#define STEPS 1400
#endif
#ifndef K
#ifndef BASEP
#define BASEP .34
#endif
#ifndef AMP
#define AMP .10
#endif
#ifndef KX
#define KX 4
#endif
#ifndef KY
#define KY 0
#endif
#ifndef OUTPUT
#define OUTPUT "hex_oblique_density_modes.csv"
#endif
#endif
#define N (WIDTH*HEIGHT)
#define BLOCK 256
#define NBL ((N+BLOCK-1)/BLOCK)
#define SNAP 4
#define NSNAP (STEPS/SNAP+1)
#define PI 3.14159265358979323846
#define CHECK(call) {cudaError_t e=call; if(e!=cudaSuccess){fprintf(stderr,"CUDA FAILURE %s:%d: %s\n",__FILE__,__LINE__,cudaGetErrorString(e));return 3;}}
__global__ void collide(const unsigned char* input,unsigned char* after,int mode){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j>=N)return;
 unsigned s=input[j]&63u;
 if(mode==0)after[j]=COLL_IDENTITY[s];
 else if(mode==1)after[j]=COLL_MIXED[s];
 else if(mode==2)after[j]=COLL_REVERSE[s];
 else after[j]=COLL_SPARSE[s];
}
__device__ __forceinline__ int wrap(int x,int L){
 if(x<0)x+=L;
 if(x>=L)x-=L;
 return x;
}
__global__ void stream6(const unsigned char *after,unsigned char *next){
 int j=blockIdx.x*blockDim.x+threadIdx.x;
 if(j>=N)return;
 const int x=j%WIDTH,y=j/WIDTH;
 // pull channel i from previous site located x-dx_i,y-dy_i:
 unsigned out=0;
 out|=(after[y*WIDTH+wrap(x-1,WIDTH)]&1u);
 out|=(after[wrap(y-1,HEIGHT)*WIDTH+x]&2u);
 out|=(after[wrap(y-1,HEIGHT)*WIDTH+wrap(x+1,WIDTH)]&4u);
 out|=(after[y*WIDTH+wrap(x+1,WIDTH)]&8u);
 out|=(after[wrap(y+1,HEIGHT)*WIDTH+x]&16u);
 out|=(after[wrap(y+1,HEIGHT)*WIDTH+wrap(x-1,WIDTH)]&32u);
 next[j]=(unsigned char)out;
}
__global__ void measure(const unsigned char* input,float *partial,
                        const float *cosx,const float *sinx,int snapshot){
 __shared__ float s0[BLOCK],s1[BLOCK],s2[BLOCK],s3[BLOCK],s4[BLOCK];
 const int t=threadIdx.x,j=blockIdx.x*blockDim.x+t;
 float a=0,b=0,m=0,p=0,q=0;
 if(j<N){
  unsigned v=input[j];
  unsigned n=__popc(v);
  int px=((v>>0)&1)-((v>>2)&1)-((v>>3)&1)+((v>>5)&1);
  int py=((v>>1)&1)+((v>>2)&1)-((v>>4)&1)-((v>>5)&1);
  a=n*cosx[j];b=n*sinx[j];m=(float)n;p=(float)px;q=(float)py;
 }
 s0[t]=a;s1[t]=b;s2[t]=m;s3[t]=p;s4[t]=q;
 __syncthreads();
 for(int k=BLOCK/2;k>0;k>>=1){
  if(t<k){s0[t]+=s0[t+k];s1[t]+=s1[t+k];s2[t]+=s2[t+k];s3[t]+=s3[t+k];s4[t]+=s4[t+k];}
  __syncthreads();
 }
 if(t==0){
  int offset=(snapshot*NBL+blockIdx.x)*5;
  partial[offset+0]=s0[0];partial[offset+1]=s1[0];partial[offset+2]=s2[0];partial[offset+3]=s3[0];partial[offset+4]=s4[0];
 }
}
int main(){
 std::vector<unsigned char> initial(N);
 std::vector<float> cosx(N),sinx(N);
 for(int y=0;y<HEIGHT;++y){
   for(int x=0;x<WIDTH;++x){
     const double ph=2*PI*(double(KX)*x/WIDTH+double(KY)*y/HEIGHT);
     cosx[y*WIDTH+x]=std::cos(ph);
     sinx[y*WIDTH+x]=std::sin(ph);
   }
 }
 std::mt19937_64 gen(27027);
 std::uniform_real_distribution<double> U(0.,1.);
 for(int y=0;y<HEIGHT;++y){
  for(int x=0;x<WIDTH;++x){
   double prob=BASEP+AMP*cosx[y*WIDTH+x];
   unsigned s=0;
   for(int i=0;i<6;++i) if(U(gen)<prob)s|=(1u<<i);
   initial[y*WIDTH+x]=(unsigned char)s;
  }
 }
 unsigned char *a=nullptr,*b=nullptr,*c=nullptr;
 float *d0=nullptr,*d1=nullptr,*parts=nullptr;
 const size_t partElems=(size_t)NSNAP*NBL*5u;
 CHECK(cudaMalloc(&a,N));CHECK(cudaMalloc(&b,N));CHECK(cudaMalloc(&c,N));
 CHECK(cudaMalloc(&d0,N*sizeof(float)));CHECK(cudaMalloc(&d1,N*sizeof(float)));
 CHECK(cudaMalloc(&parts,partElems*sizeof(float)));
 CHECK(cudaMemcpy(d0,cosx.data(),N*sizeof(float),cudaMemcpyHostToDevice));
 CHECK(cudaMemcpy(d1,sinx.data(),N*sizeof(float),cudaMemcpyHostToDevice));
 std::vector<float> hostParts(partElems);
 FILE *out=std::fopen(OUTPUT,"w");
 if(!out){puts("unable to write file");return 2;}
 std::fprintf(out,"mode,step,cos_mode,sin_mode,mass,px,py\n");
 auto start=std::chrono::steady_clock::now();
 for(int mode=0;mode<4;++mode){
   CHECK(cudaMemcpy(a,initial.data(),N,cudaMemcpyHostToDevice));
   measure<<<NBL,BLOCK>>>(a,parts,d0,d1,0);
   for(int s=1;s<=STEPS;++s){
      collide<<<NBL,BLOCK>>>(a,b,mode);
      stream6<<<NBL,BLOCK>>>(b,c);
      auto tmp=a;a=c;c=tmp;
      if(s%SNAP==0)measure<<<NBL,BLOCK>>>(a,parts,d0,d1,s/SNAP);
   }
   CHECK(cudaDeviceSynchronize());
   CHECK(cudaMemcpy(hostParts.data(),parts,partElems*sizeof(float),cudaMemcpyDeviceToHost));
   double mass0=0,px0=0,py0=0,massMin=1e20,massMax=0,pErr=0;
   for(int snap=0;snap<NSNAP;++snap){
      double tot[5]={0,0,0,0,0};
      for(int bid=0;bid<NBL;++bid){
       const float* o=&hostParts[(snap*NBL+bid)*5];
       for(int z=0;z<5;++z)tot[z]+=(double)o[z];
      }
      if(snap==0){mass0=tot[2];px0=tot[3];py0=tot[4];}
      massMin=std::min(massMin,tot[2]);massMax=std::max(massMax,tot[2]);
      pErr=std::max(pErr,std::abs(tot[3]-px0)+std::abs(tot[4]-py0));
      fprintf(out,"%d,%d,%.9f,%.9f,%.1f,%.1f,%.1f\n",mode,snap*SNAP,tot[0],tot[1],tot[2],tot[3],tot[4]);
   }
   printf("MODE=%d N=%d STEPS=%d conservation mass initial=%.0f range[%.0f,%.0f] momentum_error=%.0f\n",
       mode,N,STEPS,mass0,massMin,massMax,pErr);
   if(massMin!=massMax || pErr>0){fprintf(stderr,"CONSERVATION FAILED!\n");return 6;}
 }
 fclose(out);
 CHECK(cudaDeviceSynchronize());
 auto stop=std::chrono::steady_clock::now();
 std::printf("GPU_PASS WIDTH=%d HEIGHT=%d MODELS=4 STEPS=%d CELL_UPDATES=%llu KX=%d KY=%d P0=%g AMP=%g WALL_ms=%.3f\n",WIDTH,HEIGHT,STEPS,
 (unsigned long long)N*STEPS*4ull,KX,KY,(double)BASEP,(double)AMP,std::chrono::duration<double,std::milli>(stop-start).count());
 cudaFree(a);cudaFree(b);cudaFree(c);cudaFree(d0);cudaFree(d1);cudaFree(parts);
}
