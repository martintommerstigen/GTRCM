#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstdint>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#define W 256
#define H 256
#define N (W*H)
#define B 256
#define NB (N/B)
#define BATCH 128
#define RULES 4608
#define STEPS 500
#define SCOUNT 14
#define PI 3.14159265358979323846
#ifndef BASEP
#define BASEP .34
#endif
#ifndef AMP
#define AMP .08
#endif
#ifndef KX
#define KX 2
#endif
#ifndef OUTPUT
#define OUTPUT "hex_all_4608_gpu_acoustic_screen.csv"
#endif
#define CK(z) do{cudaError_t e=(z);if(e!=cudaSuccess){fprintf(stderr,"GPU ERROR %s:%d %s\n",__FILE__,__LINE__,cudaGetErrorString(e));return 3;}}while(0)
static const int times[SCOUNT]={0,20,40,60,80,100,120,160,200,260,320,380,440,500};
__global__ void init(const unsigned char *src,unsigned char *dest){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i<N)dest[blockIdx.y*N+i]=src[i];
}
__global__ void collide(const unsigned char *src,unsigned char *dest,const unsigned char *maps,int offset){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=N)return;
 int mode=blockIdx.y;
 dest[mode*N+i]=maps[(offset+mode)*64+(src[mode*N+i]&63u)];
}
__device__ int wrap(int i){return i<0?i+W:i>=W?i-W:i;}
__global__ void stream(const unsigned char *src,unsigned char *dest){
 int i=blockIdx.x*blockDim.x+threadIdx.x;
 if(i>=N)return;
 int mode=blockIdx.y;int base=mode*N;
 int x=i%W,y=i/W;
 unsigned v=0;
 v|=src[base+y*W+wrap(x-1)]&1u;
 v|=src[base+((y+H-1)%H)*W+x]&2u;
 v|=src[base+((y+H-1)%H)*W+wrap(x+1)]&4u;
 v|=src[base+y*W+wrap(x+1)]&8u;
 v|=src[base+((y+1)%H)*W+x]&16u;
 v|=src[base+((y+1)%H)*W+wrap(x-1)]&32u;
 dest[base+i]=(unsigned char)v;
}
__global__ void readout(const unsigned char *src,const float *cosx,float *results,int s){
 __shared__ float c[B],nn[B],px[B],py[B];
 int tid=threadIdx.x;
 int x=blockIdx.x*blockDim.x+tid,mode=blockIdx.y;
 float cc=0,n=0,p=0,q=0;
 if(x<N){
  unsigned u=src[mode*N+x];unsigned num=__popc(u);
  cc=(float)num*cosx[x%W];n=(float)num;
  p=(float)((int)((u>>0)&1)-((int)((u>>2)&1))-((int)((u>>3)&1))+((int)((u>>5)&1)));
  q=(float)((int)((u>>1)&1)+((int)((u>>2)&1))-((int)((u>>4)&1))-((int)((u>>5)&1)));
 }
 c[tid]=cc;nn[tid]=n;px[tid]=p;py[tid]=q;
 __syncthreads();
 for(int d=B/2;d>0;d>>=1){
  if(tid<d){c[tid]+=c[tid+d];nn[tid]+=nn[tid+d];px[tid]+=px[tid+d];py[tid]+=py[tid+d];}
  __syncthreads();
 }
 if(tid==0){
  int o=(((mode*SCOUNT+s)*NB+blockIdx.x)*4);
  results[o]=c[0];results[o+1]=nn[0];results[o+2]=px[0];results[o+3]=py[0];
 }
}
int main(int argc,char**argv){
 int start=0,stop=RULES;
 if(argc==3){start=std::atoi(argv[1]);stop=std::atoi(argv[2]);}
 if(start<0||stop>RULES||stop<=start||(stop-start)%BATCH!=0||start%BATCH!=0){
  fprintf(stderr,"Use start/end multiples of %d in 0..%d\n",BATCH,RULES);return 2;
 }
 std::vector<unsigned char> maps(RULES*64),x(N);
 FILE *f=fopen("hex_all_4608_collision_tables.u8","rb");
 if(!f||fread(maps.data(),1,maps.size(),f)!=maps.size()){puts("missing maps");return 3;}fclose(f);
 std::vector<float> cosx(W);
 for(int j=0;j<W;j++)cosx[j]=(float)cos(2*PI*2*j/W);
 std::mt19937_64 gen(27027);std::uniform_real_distribution<double> U(0,1);
 for(int y=0;y<H;y++)for(int j=0;j<W;j++){
  double prob=BASEP+AMP*cos(2*PI*KX*j/W);
  int bits=0;for(int k=0;k<6;k++)if(U(gen)<prob)bits|=1<<k;
  x[y*W+j]=(unsigned char)bits;
 }
 FILE *initialout=fopen("hex_all_4608_initial_state.u8","wb");
 if(!initialout)return 11;
 fwrite(x.data(),1,N,initialout);fclose(initialout);
 unsigned char *dm,*dx,*da,*db,*dc;
 float *dcos,*dres;
 CK(cudaMalloc(&dm,maps.size()));CK(cudaMalloc(&dx,N));
 CK(cudaMalloc(&da,(size_t)BATCH*N));CK(cudaMalloc(&db,(size_t)BATCH*N));
 CK(cudaMalloc(&dc,(size_t)BATCH*N));CK(cudaMalloc(&dcos,W*4));
 const size_t RES=(size_t)BATCH*SCOUNT*NB*4;
 CK(cudaMalloc(&dres,RES*sizeof(float)));
 CK(cudaMemcpy(dm,maps.data(),maps.size(),cudaMemcpyHostToDevice));
 CK(cudaMemcpy(dx,x.data(),N,cudaMemcpyHostToDevice));
 CK(cudaMemcpy(dcos,cosx.data(),W*sizeof(float),cudaMemcpyHostToDevice));
 std::vector<float> res(RES);
 FILE *out=fopen(OUTPUT,start==0?"w":"a");
 if(!out){puts("bad output");return 4;}
 if(start==0)fprintf(out,"rule,step,cos_mode,mass,px,py\n");
 auto ts=std::chrono::steady_clock::now();
 
 for(int offset=start;offset<stop;offset+=BATCH){
  init<<<dim3(NB,BATCH),B>>>(dx,da);
  int counter=0;
  readout<<<dim3(NB,BATCH),B>>>(da,dcos,dres,0);
  counter++;
  for(int t=1;t<=STEPS;t++){
    collide<<<dim3(NB,BATCH),B>>>(da,db,dm,offset);
    stream<<<dim3(NB,BATCH),B>>>(db,dc);
    unsigned char *tmp=da;da=dc;dc=tmp;
    if(counter<SCOUNT && times[counter]==t){
      readout<<<dim3(NB,BATCH),B>>>(da,dcos,dres,counter);counter++;
    }
  }
  CK(cudaDeviceSynchronize());
  CK(cudaMemcpy(res.data(),dres,RES*sizeof(float),cudaMemcpyDeviceToHost));
  for(int mode=0;mode<BATCH;mode++){
   double initMass=0,initPx=0,initPy=0;
   for(int s=0;s<SCOUNT;s++){
    double sums[4]={0,0,0,0};
    for(int b=0;b<NB;b++){
     int ix=(((mode*SCOUNT+s)*NB+b)*4);
     for(int z=0;z<4;z++)sums[z]+=(double)res[ix+z];
    }
    if(s==0){initMass=sums[1];initPx=sums[2];initPy=sums[3];}
    if(sums[1]!=initMass||sums[2]!=initPx||sums[3]!=initPy){
       fprintf(stderr,"INVARIANT FAILURE MODE %d s%d N%.2f P%.2f %.2f expected %.2f %.2f %.2f\n",
          offset+mode,s,sums[1],sums[2],sums[3],initMass,initPx,initPy);
       return 5;
    }
    fprintf(out,"%d,%d,%.7f,%.0f,%.0f,%.0f\n",offset+mode,times[s],sums[0],sums[1],sums[2],sums[3]);
   }
  }
  fflush(out);
  if((offset-start)/BATCH % 4==3){
    auto now=std::chrono::steady_clock::now();
    fprintf(stderr,"PROGRESS rules=%d/%d GPU+copy_elapsed_s=%.3f\n",
      offset+BATCH,stop,std::chrono::duration<double>(now-ts).count());
  }
 }
 fclose(out);
 CK(cudaDeviceSynchronize());
 auto te=std::chrono::steady_clock::now();
 printf("GPU_ALL done_rules=%d N=%d time_steps=%d total_cell_updates=%llu elapsed_seconds=%.4f BASEP=%g AMP=%g KX=%d invariants_verified_every_snapshot=yes\n",
 stop-start,N,STEPS,(unsigned long long)(stop-start)*N*STEPS,
 std::chrono::duration<double>(te-ts).count(),(double)BASEP,(double)AMP,KX);
 cudaFree(dm);cudaFree(dx);cudaFree(da);cudaFree(db);cudaFree(dc);cudaFree(dcos);cudaFree(dres);
}
