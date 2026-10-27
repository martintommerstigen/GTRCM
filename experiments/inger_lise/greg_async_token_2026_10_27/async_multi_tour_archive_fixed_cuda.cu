#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <map>
#include <chrono>
#define L 8
#define NP 65536
__device__ __forceinline__ unsigned gate_and_read(unsigned &a,unsigned &b,unsigned &m,unsigned rule,int j){
 unsigned mask=1u<<j;
 unsigned left=(b>>((j+L-1)%L))&1u;
 unsigned center=(b>>j)&1u;
 unsigned right=(b>>((j+1)%L))&1u;
 unsigned p=(left<<2)|(center<<1)|right;
 unsigned c=((a>>j)&1u)^((rule>>p)&1u)^((m>>j)&1u);
 unsigned oldm=(m>>j)&1u;
 a=(a&~mask)|(center<<j);
 b=(b&~mask)|(c<<j);
 m=(m&~mask)|((oldm^c)<<j);
 return (oldm^c);
}

__global__ void exhaustive(unsigned short *outTwo,unsigned short *outThree){
 unsigned prep=blockIdx.x,rule=threadIdx.x;
 unsigned a=prep>>8,b=prep&255u,m=0u,q1=0u,q2=0u;
 unsigned sig2=0,sig3=0;
 for(int tour=0;tour<3;++tour){
  for(int j=0;j<L;++j){
    unsigned mnew=gate_and_read(a,b,m,rule,j);
    if(tour==0)q1=(q1&~(1u<<j))|(mnew<<j);
    if(tour==1)q2=(q2&~(1u<<j))|(mnew<<j);
  }
  if(tour==1)sig2=q1|(m<<8);
 }
 sig3=q1|(q2<<8)|(m<<16);
 __shared__ unsigned vals[256];
 unsigned signatures[2]={sig2,sig3};
 for(int caseid=0;caseid<2;++caseid){
   vals[rule]=signatures[caseid];
   __syncthreads();
   for(unsigned size=2;size<=256;size<<=1){
     for(unsigned stride=size>>1;stride>0;stride>>=1){
       unsigned own=vals[rule],other=vals[rule^stride];
       __syncthreads(); // all lanes finish cross-warp shared READ before any WRITE
       bool asc=(rule&size)==0;
       bool chooseMin=asc ^ ((rule&stride)!=0);
       vals[rule]=chooseMin?(own<other?own:other):(own>other?own:other);
       __syncthreads();
     }
   }
   unsigned unique=(rule==0 || vals[rule]!=vals[rule-1])?1u:0u;
   __syncthreads(); // close read-after-write race on adjacent sorted keys
   vals[rule]=unique;
   __syncthreads();
   for(int stride=128;stride>0;stride>>=1){
      if(rule<(unsigned)stride)vals[rule]+=vals[rule+stride];
      __syncthreads();
   }
   if(rule==0){
       if(caseid==0)outTwo[prep]=vals[0];
       else outThree[prep]=vals[0];
   }
   __syncthreads();
 }
}
int main(){
 unsigned short *d2=0,*d3=0;
 cudaMalloc(&d2,NP*sizeof(unsigned short));
 cudaMalloc(&d3,NP*sizeof(unsigned short));
 auto t=std::chrono::steady_clock::now();
 exhaustive<<<NP,256>>>(d2,d3);
 auto e=cudaDeviceSynchronize();
 if(e!=cudaSuccess){fprintf(stderr,"CUDA ERROR: %s\n",cudaGetErrorString(e));return 2;}
 auto f=std::chrono::steady_clock::now();
 std::vector<unsigned short> a(NP),b(NP);
 cudaMemcpy(a.data(),d2,NP*sizeof(unsigned short),cudaMemcpyDeviceToHost);
 cudaMemcpy(b.data(),d3,NP*sizeof(unsigned short),cudaMemcpyDeviceToHost);
 cudaFree(d2);cudaFree(d3);
 printf("METADATA initial_preps=%d laws=256 tours=2,3 trajectories_per_tour=%u GPU_ms=%.3f\n",NP,NP*256u,
   std::chrono::duration<double,std::milli>(f-t).count());
 for(int t=0;t<2;++t){
  auto&v=t==0?a:b;unsigned max=0,min=256,best=0;unsigned long long sum=0;
  std::map<unsigned,unsigned>hist;
  for(unsigned i=0;i<NP;++i){unsigned z=v[i];hist[z]++;sum+=z;
    if(z>max){max=z;best=i;}if(z<min)min=z;}
  printf("TOURS %d BEST_DISTINCT %u PREP_a %u PREP_b %u COUNT_BEST %u WORST %u MEAN %.9f PERFECT_PREPS %u\n",
     t+2,max,best>>8,best&255u,hist[max],min,double(sum)/NP,hist[256]);
  for(auto[k,ct]:hist)printf("DISTINCT,%d,%u,%u\n",t+2,k,ct);
 }
 FILE *out=fopen("async_multi_tour_exhaustive_unique.csv","w");
 if(!out)return 3;
 fprintf(out,"a,b,distinct_two_tours,distinct_three_tours\n");
 for(unsigned i=0;i<NP;++i)fprintf(out,"%u,%u,%u,%u\n",i>>8,i&255u,a[i],b[i]);
 fclose(out);
 return 0;
}
