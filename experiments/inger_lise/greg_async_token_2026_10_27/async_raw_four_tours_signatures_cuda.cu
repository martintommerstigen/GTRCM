#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <chrono>
#define NP 65536
#define R 256
__global__ void results(unsigned *o1,unsigned *o2,unsigned *o3,unsigned *o4){
 unsigned prep=blockIdx.x,r=threadIdx.x,a=prep>>8,b=prep&255u,m=0,q1=0,q2=0,q3=0;
 unsigned sig1=0,sig2=0,sig3=0,sig4=0;
 for(int lap=0;lap<4;++lap){
  for(int j=0;j<8;++j){
   unsigned mask=1u<<j;
   unsigned l=(b>>((j+7)%8))&1u,mid=(b>>j)&1u,rt=(b>>((j+1)%8))&1u;
   unsigned p=(l<<2)|(mid<<1)|rt;
   unsigned u=((a>>j)&1u)^((r>>p)&1u)^((m>>j)&1u);
   unsigned nv=((m>>j)&1u)^u;
   a=(a&~mask)|(mid<<j);
   b=(b&~mask)|(u<<j);
   m=(m&~mask)|(nv<<j);
   if(lap==0)q1=(q1&~mask)|(nv<<j);
   if(lap==1)q2=(q2&~mask)|(nv<<j);
   if(lap==2)q3=(q3&~mask)|(nv<<j);
  }
  if(lap==0)sig1=m;
  if(lap==1)sig2=q1|(m<<8);
  if(lap==2)sig3=q1|(q2<<8)|(m<<16);
 }
 sig4=q1|(q2<<8)|(q3<<16)|(m<<24);
 const unsigned ix=prep*R+r;
 o1[ix]=sig1;o2[ix]=sig2;o3[ix]=sig3;o4[ix]=sig4;
}
int main(){
 const size_t n=(size_t)NP*R;
 unsigned *d[4];
 for(int j=0;j<4;j++){
  auto e=cudaMalloc(&d[j],n*sizeof(unsigned));
  if(e!=cudaSuccess){fprintf(stderr,"ERROR %d:%s\n",j,cudaGetErrorString(e));return 2;}
 }
 auto t=std::chrono::steady_clock::now();
 results<<<NP,R>>>(d[0],d[1],d[2],d[3]);
 auto e=cudaDeviceSynchronize();
 if(e!=cudaSuccess){fprintf(stderr,"ERROR kernel %s\n",cudaGetErrorString(e));return 3;}
 auto t2=std::chrono::steady_clock::now();
 std::vector<unsigned> h(n);
 for(int j=0;j<4;j++){
  cudaMemcpy(h.data(),d[j],n*sizeof(unsigned),cudaMemcpyDeviceToHost);
  char path[120];sprintf(path,"async_raw_tour_%d_signatures.u32",j+1);
  FILE *f=fopen(path,"wb");if(!f)return 4;
  fwrite(h.data(),sizeof(unsigned),n,f);fclose(f);
  cudaFree(d[j]);
 }
 printf("METADATA preps=%d rules=%d trajectories=%zu tours=1..4 GPU_ms=%.3f output_four_x_64MB=yes\n",
  NP,R,n,std::chrono::duration<double,std::milli>(t2-t).count());
}
