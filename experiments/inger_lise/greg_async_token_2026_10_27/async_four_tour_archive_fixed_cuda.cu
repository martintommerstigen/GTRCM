#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <map>
#include <chrono>
#define L 8
#define NP 65536
__device__ __forceinline__ unsigned gate(unsigned &a,unsigned &b,unsigned &m,unsigned rule,int j){
 unsigned mask=1u<<j;
 unsigned left=(b>>((j+L-1)%L))&1u;
 unsigned mid=(b>>j)&1u;
 unsigned right=(b>>((j+1)%L))&1u;
 unsigned p=(left<<2)|(mid<<1)|right;
 unsigned c=((a>>j)&1u)^((rule>>p)&1u)^((m>>j)&1u);
 unsigned mnew=((m>>j)&1u)^c;
 a=(a&~mask)|(mid<<j);b=(b&~mask)|(c<<j);m=(m&~mask)|(mnew<<j);
 return mnew;
}
__global__ void scan(unsigned short *result){
 unsigned prep=blockIdx.x,rule=threadIdx.x;
 unsigned a=prep>>8,b=prep&255u,m=0,q1=0,q2=0,q3=0;
 for(int tour=0;tour<4;++tour){
  for(int j=0;j<L;++j){
   unsigned v=gate(a,b,m,rule,j);
   if(tour==0)q1=(q1&~(1u<<j))|(v<<j);
   if(tour==1)q2=(q2&~(1u<<j))|(v<<j);
   if(tour==2)q3=(q3&~(1u<<j))|(v<<j);
  }
 }
 unsigned sig=q1|(q2<<8)|(q3<<16)|(m<<24);
 __shared__ unsigned v[256];
 v[rule]=sig;
 __syncthreads();
 for(unsigned sz=2;sz<=256;sz<<=1)
  for(unsigned st=sz>>1;st>0;st>>=1){
   unsigned a=v[rule],b=v[rule^st];
       __syncthreads(); // all lanes finish cross-warp shared READ before any WRITE
   bool takeMin=((rule&sz)==0)^((rule&st)!=0);
   v[rule]=takeMin?(a<b?a:b):(a>b?a:b);
   __syncthreads();
  }
 unsigned u=(rule==0 || v[rule]!=v[rule-1])?1u:0u;
 __syncthreads(); // all threads read original sorted keys before any write
 v[rule]=u;__syncthreads();
 for(int st=128;st>0;st>>=1){
  if(rule<(unsigned)st)v[rule]+=v[rule+st];
  __syncthreads();
 }
 if(rule==0)result[prep]=v[0];
}
int main(){
 unsigned short *d=nullptr;
 auto e=cudaMalloc(&d,NP*sizeof(unsigned short));
 if(e!=cudaSuccess){printf("ERROR alloc %s\n",cudaGetErrorString(e));return 2;}
 auto t=std::chrono::steady_clock::now();
 scan<<<NP,256>>>(d);
 e=cudaDeviceSynchronize();
 if(e!=cudaSuccess){printf("ERROR kernel %s\n",cudaGetErrorString(e));return 3;}
 auto f=std::chrono::steady_clock::now();
 std::vector<unsigned short> v(NP);cudaMemcpy(v.data(),d,NP*sizeof(unsigned short),cudaMemcpyDeviceToHost);cudaFree(d);
 unsigned best=0,bestPrep=0,min=256;unsigned long long total=0;
 std::map<unsigned,unsigned>hist;
 for(unsigned p=0;p<NP;++p){unsigned z=v[p];hist[z]++;total+=z;
   if(z>best){best=z;bestPrep=p;}if(z<min)min=z;}
 printf("METADATA 4 tours physical local token 65536 preparations *256 rules = 16777216 trajectories and 536870912 local events, GPU_ms=%.3f\n",
 std::chrono::duration<double,std::milli>(f-t).count());
 printf("BEST %u PREP_A %u PREP_B %u PERFECT_PREPS %u MIN %u MEAN %.6f\n",
 best,bestPrep>>8,bestPrep&255,hist[256],min,double(total)/NP);
 for(auto [k,n]:hist)printf("COUNT,%u,%u\n",k,n);
 FILE *o=fopen("async_four_tour_exhaustive_unique.csv","w");
 if(!o)return 4;
 fprintf(o,"a,b,distinct_four_tours\n");
 for(unsigned p=0;p<NP;++p)fprintf(o,"%u,%u,%u\n",p>>8,p&255,v[p]);
 fclose(o);
}
