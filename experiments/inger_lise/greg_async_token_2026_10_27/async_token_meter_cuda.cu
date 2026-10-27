#include <cuda_runtime.h>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <chrono>
#define L 20
#define PER_RULE 4096
#define NRULE 256
#define SWEEPS 24
#define NF 12
#define MASK ((1u<<L)-1u)
__device__ __forceinline__ unsigned rnd(unsigned s){s^=s<<13;s^=s>>17;s^=s<<5;return s;}
__device__ __forceinline__ unsigned f(unsigned b, unsigned rule,int j){
 int jl=j?j-1:L-1;int jr=j==L-1?0:j+1;
 unsigned p=(((b>>jl)&1u)<<2)|(((b>>j)&1u)<<1)|((b>>jr)&1u);
 return (rule>>p)&1u;
}
// Physical local event, including active meter memory m.
// u = old a_j XOR F(three actual b-bits) XOR old m_j.
// Then a_j' = old b_j, b_j' = u, m_j' = old m_j XOR u.
__device__ __forceinline__ void gate(unsigned &a,unsigned &b,unsigned &m,unsigned rule,int j,bool coupled){
 const unsigned bit=1u<<j;
 unsigned bj=(b>>j)&1u,aj=(a>>j)&1u,mj=(m>>j)&1u;
 unsigned u=aj^f(b,rule,j)^(coupled?mj:0u);
 a=(a&~bit)|(bj<<j);
 b=(b&~bit)|(u<<j);
 if(coupled)m=(m&~bit)|((mj^u)<<j);
}
__global__ void batch(unsigned long long *tot){
 unsigned idx=blockIdx.x*blockDim.x+threadIdx.x;
 if(idx>=NRULE*PER_RULE)return;
 unsigned rule=idx/PER_RULE,rep=idx%PER_RULE;
 unsigned seed=rnd(0x9e3779b9u^(rule*2654435761u)^(rep*2246822519u+17u));
 unsigned a=seed&MASK;seed=rnd(seed);unsigned b=seed&MASK;
 unsigned ap=a,bp=b,mp=0; // + (clockwise) active
 unsigned am=a,bm=b,mm=0; // - (counterclockwise) active
 unsigned az=a,bz=b,mz=0; // clockwise passive: not feeding meter back
 seed=rnd(seed);int j0=seed%L;
 int jp=j0,jm=j0,jz=j0;
 unsigned first_direction=0,first_dirAB=0,first_effect=0;
 unsigned retp=0,retm=0,disagreeTours=0;
 unsigned first_direction_nonzero=0;
 for(int sw=1;sw<=SWEEPS;++sw){
   for(int k=0;k<L;++k){
      gate(ap,bp,mp,rule,jp,true);
      gate(am,bm,mm,rule,jm,true);
      gate(az,bz,mz,rule,jz,false);
      jp=jp==L-1?0:jp+1;
      jm=jm==0?L-1:jm-1;
      jz=jz==L-1?0:jz+1;
   }
   unsigned dirDiff=__popc(ap^am)+__popc(bp^bm)+__popc(mp^mm);
   if(dirDiff)disagreeTours++;
   if(sw==1){
       first_direction=dirDiff;
       first_dirAB=__popc(ap^am)+__popc(bp^bm);
       first_effect=__popc(ap^az)+__popc(bp^bz);
       first_direction_nonzero=(dirDiff!=0);
   }
   if(!retp && ap==a && bp==b && mp==0u)retp=sw;
   if(!retm && am==a && bm==b && mm==0u)retm=sw;
 }
 unsigned finDir=__popc(ap^am)+__popc(bp^bm)+__popc(mp^mm);
 unsigned finAct=__popc(ap^az)+__popc(bp^bz);
 unsigned finClock=__popc(mp);
 unsigned pos=rule*NF;
 atomicAdd(&tot[pos+0],(unsigned long long)first_direction);
 atomicAdd(&tot[pos+1],(unsigned long long)first_direction_nonzero);
 atomicAdd(&tot[pos+2],(unsigned long long)first_dirAB);
 atomicAdd(&tot[pos+3],(unsigned long long)first_effect);
 atomicAdd(&tot[pos+4],(unsigned long long)finDir);
 atomicAdd(&tot[pos+5],(unsigned long long)(finDir!=0));
 atomicAdd(&tot[pos+6],(unsigned long long)finAct);
 atomicAdd(&tot[pos+7],(unsigned long long)(finAct!=0));
 atomicAdd(&tot[pos+8],(unsigned long long)finClock);
 atomicAdd(&tot[pos+9],(unsigned long long)(retp!=0));
 atomicAdd(&tot[pos+10],(unsigned long long)(retm!=0));
 atomicAdd(&tot[pos+11],(unsigned long long)disagreeTours);
}
int main(){
 size_t count=NRULE*NF,bytes=count*sizeof(unsigned long long);
 unsigned long long* d=0;cudaError_t e=cudaMalloc(&d,bytes);
 if(e!=cudaSuccess){fprintf(stderr,"Malloc: %s\n",cudaGetErrorString(e));return 2;}
 cudaMemset(d,0,bytes);
 auto start=std::chrono::steady_clock::now();
 batch<<<(NRULE*PER_RULE+255)/256,256>>>(d);
 e=cudaDeviceSynchronize();
 if(e!=cudaSuccess){fprintf(stderr,"CUDA: %s\n",cudaGetErrorString(e));return 3;}
 auto stop=std::chrono::steady_clock::now();
 std::vector<unsigned long long> h(count);
 cudaMemcpy(h.data(),d,bytes,cudaMemcpyDeviceToHost);cudaFree(d);
 printf("METADATA L=%d rules=%d per_rule=%d sweeps=%d events_per_trajectory=%d total_event_instances=%llu kernel_ms=%.3f\n",
 L,NRULE,PER_RULE,SWEEPS,SWEEPS*L,
 (unsigned long long)NRULE*PER_RULE*SWEEPS*L*3ull,
 std::chrono::duration<double,std::milli>(stop-start).count());
 puts("rule,first_dir_hamming,first_dir_fraction,first_dir_ab_hamming,first_meter_backreaction,final_dir_hamming,final_dir_fraction,final_meter_backreaction,final_meter_fraction,final_meter_ones,return_cw_within_horizon,return_ccw_within_horizon,disagree_sweeps");
 for(unsigned rule=0;rule<NRULE;++rule){
   auto *p=&h[rule*NF];
   printf("%u",rule);
   for(unsigned k=0;k<NF;++k)printf(",%.9f",double(p[k])/PER_RULE);
   puts("");
 }
}
