#include <cuda_runtime.h>
#include <cstdio>
#include <vector>
#include <random>
#include <cmath>
#include <chrono>
#include <algorithm>
#include "hex_collision_tables.cuh"
#define W 2048
#define H 2048
#define N (W*H)
#define KX 16
#define AMP .08
#define PI 3.14159265358979323846
#define STEPS 1400
#define SNAP 20
#define NSNAP (STEPS/SNAP+1)
#define B 256
#define NB (N/B)
#define CK(z) do{cudaError_t e=(z);if(e!=cudaSuccess){fprintf(stderr,"CUDA %d %s\n",__LINE__,cudaGetErrorString(e));return 4;}}while(0)
__global__ void microgate(const unsigned short *src,unsigned short *dst,int active,int reverse){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 unsigned v=src[i];
 unsigned s=v&63u,m=(v>>6)&1u;
 if(!reverse){
    if(!active){dst[i]=(unsigned short)(COLL_MIXED[s]|(m<<6));}
    else {
       unsigned nm=m^(s&1u);
       unsigned ns=nm?COLL_REVERSE[s]:COLL_MIXED[s];
       dst[i]=(unsigned short)(ns|(nm<<6));
    }
 }else{
    if(!active){dst[i]=(unsigned short)(COLL_REVERSE[s]|(m<<6));}
    else {
       unsigned os=m?COLL_MIXED[s]:COLL_REVERSE[s];
       unsigned om=m^(os&1u);
       dst[i]=(unsigned short)(os|(om<<6));
    }
 }
}
__device__ __forceinline__ int wrap(int v){return v<0?v+W:(v>=W?v-W:v);}
__global__ void transport(const unsigned short *src,unsigned short *dst,int backward){
 int i=blockIdx.x*blockDim.x+threadIdx.x;if(i>=N)return;
 int x=i%W,y=i/W;unsigned v=src[i]&64u;
 if(!backward){
 v|=src[y*W+wrap(x-1)]&1u;
 v|=src[((y+H-1)%H)*W+x]&2u;
 v|=src[((y+H-1)%H)*W+wrap(x+1)]&4u;
 v|=src[y*W+wrap(x+1)]&8u;
 v|=src[((y+1)%H)*W+x]&16u;
 v|=src[((y+1)%H)*W+wrap(x-1)]&32u;
 }else{
 v|=src[y*W+wrap(x+1)]&1u;
 v|=src[((y+1)%H)*W+x]&2u;
 v|=src[((y+1)%H)*W+wrap(x-1)]&4u;
 v|=src[y*W+wrap(x-1)]&8u;
 v|=src[((y+H-1)%H)*W+x]&16u;
 v|=src[((y+H-1)%H)*W+wrap(x+1)]&32u;
 }
 dst[i]=(unsigned short)v;
}
__global__ void observe(const unsigned short *src,const float *cosx,float *parts,int snap){
 __shared__ float signal[B],mass[B],px[B],py[B],meter[B],metercos[B];
 int thread=threadIdx.x,i=blockIdx.x*blockDim.x+thread;
 float a=0,b=0,c=0,d=0,e=0,f=0;
 if(i<N){
    unsigned v=src[i],occ=v&63u;
    b=(float)__popc(occ);
    c=(float)((int)((occ>>0)&1)-(int)((occ>>2)&1)-(int)((occ>>3)&1)+(int)((occ>>5)&1));
    d=(float)((int)((occ>>1)&1)+(int)((occ>>2)&1)-(int)((occ>>4)&1)-(int)((occ>>5)&1));
    e=(float)((v>>6)&1u);
    a=b*cosx[i%W];f=e*cosx[i%W];
 }
 signal[thread]=a;mass[thread]=b;px[thread]=c;py[thread]=d;meter[thread]=e;metercos[thread]=f;
 __syncthreads();
 for(int shift=B/2;shift>0;shift>>=1){
   if(thread<shift){
     signal[thread]+=signal[thread+shift];mass[thread]+=mass[thread+shift];
     px[thread]+=px[thread+shift];py[thread]+=py[thread+shift];
     meter[thread]+=meter[thread+shift];metercos[thread]+=metercos[thread+shift];
   }
   __syncthreads();
 }
 if(thread==0){
  int z=(snap*NB+blockIdx.x)*6;
  parts[z]=signal[0];parts[z+1]=mass[0];parts[z+2]=px[0];
  parts[z+3]=py[0];parts[z+4]=meter[0];parts[z+5]=metercos[0];
 }
}

double information(const long long *hist,bool onlyN0){
 long long M[2]={0,0},S[64]={},P[2][64]={};
 for(int raw=0;raw<128;raw++){
   int m=(raw>>6)&1,st=raw&63;
   int v=onlyN0?(st&1):st;
   long long n=hist[raw];
   P[m][v]+=n;M[m]+=n;S[v]+=n;
 }
 double I=0,total=(double)(M[0]+M[1]);
 for(int m=0;m<2;m++)for(int v=0;v<(onlyN0?2:64);v++){
   if(P[m][v] && M[m] && S[v]){
     double joint=(double)P[m][v]/total;
     double denom=(double)M[m]*(double)S[v]/(total*total);
     I+=joint*log2(joint/denom);
   }
 }
 return I;
}

int main(){
 std::vector<unsigned short> init(N),end(N);
 std::vector<float> c(W);
 for(int x=0;x<W;x++)c[x]=(float)cos(2*PI*KX*x/W);
 std::mt19937_64 rng(27027);std::uniform_real_distribution<double> U(0.,1.);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){
   double p=.34+AMP*cos(2*PI*KX*x/W);
   unsigned s=0;
   for(int i=0;i<6;i++)if(U(rng)<p)s|=1u<<i;
   init[y*W+x]=(unsigned short)s;
 }
 unsigned short *a=0,*b=0,*cnext=0;float *dcos=0,*parts=0;
 CK(cudaMalloc(&a,N*sizeof(unsigned short)));CK(cudaMalloc(&b,N*sizeof(unsigned short)));
 CK(cudaMalloc(&cnext,N*sizeof(unsigned short)));
 CK(cudaMalloc(&dcos,W*sizeof(float)));
 CK(cudaMalloc(&parts,(size_t)NSNAP*NB*6*sizeof(float)));
 CK(cudaMemcpy(dcos,c.data(),W*sizeof(float),cudaMemcpyHostToDevice));
 std::vector<float> sample((size_t)NSNAP*NB*6);
 std::vector<unsigned short> inspect(N);
 FILE *infolog=fopen("hex_7bit_meter_information_trace.csv","w");
 if(!infolog)return 11;
 fprintf(infolog,"step,meter_fraction,mutual_information_meter_with_current_n0_bits,mutual_information_meter_with_full_current_microstate_bits\n");
 FILE *data=fopen("hex_active_internal_meter_coupled_gpu.csv","w");
 if(!data)return 2;
 fprintf(data,"mode_active,step,density_cos,number,px,py,meter_ones,meter_cos\n");
 auto t0=std::chrono::steady_clock::now();
 for(int mode=0;mode<2;mode++){
   CK(cudaMemcpy(a,init.data(),N*sizeof(unsigned short),cudaMemcpyHostToDevice));
   observe<<<NB,B>>>(a,dcos,parts,0);
   for(int t=1;t<=STEPS;t++){
      microgate<<<NB,B>>>(a,b,mode,0);
      transport<<<NB,B>>>(b,cnext,0);
      auto tptr=a;a=cnext;cnext=tptr;
      if(t%SNAP==0)observe<<<NB,B>>>(a,dcos,parts,t/SNAP);
      if(mode==1 && (t==1||t==2||t==5||t==10||t==20||t==40||t==80||
                       t==160||t==320||t==800||t==1400)){
        CK(cudaDeviceSynchronize());
        CK(cudaMemcpy(inspect.data(),a,N*sizeof(unsigned short),cudaMemcpyDeviceToHost));
        long long hist[128]={};
        for(int j=0;j<N;j++)hist[inspect[j]&127u]++;
        long long meterCount=0;
        for(int j=64;j<128;j++)meterCount+=hist[j];
        fprintf(infolog,"%d,%.10f,%.12f,%.12f\n",t,(double)meterCount/N,
          information(hist,true),information(hist,false));
        fflush(infolog);
      }

   }
   CK(cudaDeviceSynchronize());
   CK(cudaMemcpy(sample.data(),parts,sample.size()*sizeof(float),cudaMemcpyDeviceToHost));
   double n0=0,px0=0,py0=0;
   for(int s=0;s<NSNAP;s++){
    double sums[6]={0,0,0,0,0,0};
    for(int blk=0;blk<NB;blk++){
      int idx=(s*NB+blk)*6;
      for(int v=0;v<6;v++)sums[v]+=(double)sample[idx+v];
    }
    if(s==0){n0=sums[1];px0=sums[2];py0=sums[3];}
    if(sums[1]!=n0||sums[2]!=px0||sums[3]!=py0){
       fprintf(stderr,"INVARIANT FAILED mode=%d s=%d\n",mode,s);return 5;
    }
    fprintf(data,"%d,%d,%.9f,%.0f,%.0f,%.0f,%.0f,%.9f\n",
       mode,s*SNAP,sums[0],sums[1],sums[2],sums[3],sums[4],sums[5]);
   }
   // Reverse all 1400 complete field-meter steps:
   // after directed streaming, unstream with local meter unchanged;
   // invert the actively controlled local collision+meter update.
   for(int t=STEPS;t>=1;t--){
     transport<<<NB,B>>>(a,b,1);
     microgate<<<NB,B>>>(b,cnext,mode,1);
     auto tptr=a;a=cnext;cnext=tptr;
   }
   CK(cudaDeviceSynchronize());
   CK(cudaMemcpy(end.data(),a,N*sizeof(unsigned short),cudaMemcpyDeviceToHost));
   long errors=0;for(int j=0;j<N;j++)errors+=(end[j]!=init[j]);
   printf("MODE_ACTIVE=%d site_bits=%d count=%.0f px=%.0f py=%.0f exact_reversal_mismatch=%ld\n",
      mode,N,n0,px0,py0,errors);
   if(errors)return 6;
 }
 fclose(data);fclose(infolog);
 auto tf=std::chrono::steady_clock::now();
 printf("PASS coupled physical internal meter, active and passive, sites=%d steps=%d forward_backward=%llu time_ms=%.3f\n",
 N,STEPS,(unsigned long long)N*STEPS*2ull*2ull,
 std::chrono::duration<double,std::milli>(tf-t0).count());
 cudaFree(a);cudaFree(b);cudaFree(cnext);cudaFree(dcos);cudaFree(parts);
}
