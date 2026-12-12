// z-buffer rasterizer: reads tris (9 floats xyz screen-space) + rgb per tri from stdin binary, writes ppm
#include <stdio.h>
#include <stdlib.h>
#include <float.h>
int main(int argc,char**argv){int W=atoi(argv[1]),H=atoi(argv[2]),N;fread(&N,4,1,stdin);
float*t=malloc(N*12*4);fread(t,4,N*12,stdin);
float*zb=malloc(W*H*4);unsigned char*im=malloc(W*H*3);
for(int i=0;i<W*H;i++){zb[i]=-FLT_MAX;im[3*i]=255;im[3*i+1]=0;im[3*i+2]=255;}
for(int k=0;k<N;k++){float*p=t+k*12;float x0=p[0],y0=p[1],z0=p[2],x1=p[3],y1=p[4],z1=p[5],x2=p[6],y2=p[7],z2=p[8];
 float minx=x0<x1?(x0<x2?x0:x2):(x1<x2?x1:x2),maxx=x0>x1?(x0>x2?x0:x2):(x1>x2?x1:x2);
 float miny=y0<y1?(y0<y2?y0:y2):(y1<y2?y1:y2),maxy=y0>y1?(y0>y2?y0:y2):(y1>y2?y1:y2);
 int ax=(int)minx,bx=(int)maxx+1,ay=(int)miny,by=(int)maxy+1;if(ax<0)ax=0;if(ay<0)ay=0;if(bx>=W)bx=W-1;if(by>=H)by=H-1;
 float d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2);if(d==0)continue;
 for(int y=ay;y<=by;y++)for(int x=ax;x<=bx;x++){float px=x+.5f,py=y+.5f;
  float w0=((y1-y2)*(px-x2)+(x2-x1)*(py-y2))/d,w1=((y2-y0)*(px-x2)+(x0-x2)*(py-y2))/d,w2=1-w0-w1;
  if(w0<0||w1<0||w2<0)continue;float z=w0*z0+w1*z1+w2*z2;int i=y*W+x;
  if(z>zb[i]){zb[i]=z;im[3*i]=(unsigned char)p[9];im[3*i+1]=(unsigned char)p[10];im[3*i+2]=(unsigned char)p[11];}}}
printf("P6\n%d %d\n255\n",W,H);fwrite(im,1,W*H*3,stdout);return 0;}
