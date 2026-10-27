#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <chrono>
#include <algorithm>
#define L 12
#define MASK ((1u<<L)-1u)
#define PER_RULE 2048
#define NRULES 256
#define STEPS 64
#define NF 6
__device__ __forceinline__ unsigned xorshift(unsigned v) {
 v ^= v<<13; v ^= v>>17; v ^= v<<5; return v;
}
__device__ __forceinline__ unsigned evolve(unsigned b, unsigned rule) {
 unsigned nxt=0;
 #pragma unroll
 for(int i=0;i<L;++i) {
   unsigned left=(b>>((i+L-1)%L))&1u;
   unsigned mid=(b>>i)&1u;
   unsigned right=(b>>((i+1)%L))&1u;
   unsigned pattern=(left<<2)|(mid<<1)|right;
   nxt |= ((rule>>pattern)&1u)<<i;
 }
 return nxt;
}
__global__ void sweep(unsigned long long *out){
 const int idx=blockIdx.x*blockDim.x+threadIdx.x;
 if(idx>=NRULES*PER_RULE)return;
 const unsigned rule=idx/PER_RULE;
 const unsigned sample=idx%PER_RULE;
 unsigned seed=xorshift(0x9e3779b9u ^ (rule*2654435761u) ^ (sample*2246822519u+17u));
 unsigned a=seed&MASK; seed=xorshift(seed); unsigned b=seed&MASK;
 unsigned ap=a,bp=b^1u;
 unsigned originA=a,originB=b; 
 unsigned ret=0,period=0,activity=0;
 for(int t=1;t<=STEPS;++t){
   unsigned next=a^evolve(b,rule);
   unsigned nextp=ap^evolve(bp,rule);
   activity+=__popc(b^next);
   a=b;b=next;ap=bp;bp=nextp;
   if(!ret && a==originA && b==originB){ret=1;period=t;}
 }
 unsigned total=__popc(b^bp)+__popc(a^ap);
 const int offset=rule*NF;
 atomicAdd(&out[offset+0],(unsigned long long)ret);
 atomicAdd(&out[offset+1],(unsigned long long)period);
 atomicAdd(&out[offset+2],(unsigned long long)__popc(b^bp));
 atomicAdd(&out[offset+3],(unsigned long long)total);
 atomicAdd(&out[offset+4],(unsigned long long)activity);
 atomicAdd(&out[offset+5],(unsigned long long)__popc(b));
}
int main(int argc,char **argv){
 size_t bytes=NRULES*NF*sizeof(unsigned long long);
 unsigned long long *d=0;
 cudaError_t e=cudaMalloc((void**)&d,bytes);
 if(e!=cudaSuccess){fprintf(stderr,"cudaMalloc: %s\n",cudaGetErrorString(e));return 2;}
 cudaMemset(d,0,bytes);
 auto tic=std::chrono::steady_clock::now();
 sweep<<<(NRULES*PER_RULE+255)/256,256>>>(d);
 e=cudaDeviceSynchronize();
 if(e!=cudaSuccess){fprintf(stderr,"CUDA: %s\n",cudaGetErrorString(e));return 3;}
 auto toc=std::chrono::steady_clock::now();
 std::vector<unsigned long long> out(NRULES*NF);
 cudaMemcpy(out.data(),d,bytes,cudaMemcpyDeviceToHost);
 cudaFree(d);
 printf("METADATA gpu=RTX5060Ti L=%d samples_rule=%d rules=%d horizon=%d trajectories=%d ms=%.3f\n",
  L,PER_RULE,NRULES,STEPS,NRULES*PER_RULE,
  std::chrono::duration<double,std::milli>(toc-tic).count());
 puts("rule,return_rate,mean_return_period_including_nonreturn0,probe_current_hamming,probe_two_layer_hamming,activity_per_step,final_density");
 for(int rule=0;rule<NRULES;++rule){
  const auto *p=&out[rule*NF];
  printf("%d,%.8f,%.8f,%.8f,%.8f,%.8f,%.8f\n",rule,
    double(p[0])/PER_RULE,double(p[1])/PER_RULE,
    double(p[2])/PER_RULE,double(p[3])/PER_RULE,
    double(p[4])/(PER_RULE*STEPS),double(p[5])/(PER_RULE*L));
 }
 return 0;
}
