#include <cmath>
#include <algorithm>
#include <vector>
#include <cstdint>
using namespace std;
struct V{float x,y,z;};
extern "C" void render(int w,int h,int n,const V *points, const uint8_t *rgb, uint8_t *rgba, uint8_t *wire){
 vector<float> depth(w*h,-1e9);
 for(int i=0;i<n;i++){
  const V *q=points+i*4;
  for(int k=0;k<2;k++){
   auto &a=q[k*2], &b=q[k*2+1], &c=q[2-k*2];
   float x=b.x-a.x,y=b.y-a.y,u=c.x-a.x,v=c.y-a.y,D=x*v-y*u;
   if(abs(D)<0.00001f)continue;
   int x0=max(0,(int)ceil(min({a.x,b.x,c.x}))),x1=min(w-1,(int)max({a.x,b.x,c.x}));
   int y0=max(0,(int)ceil(min({a.y,b.y,c.y}))),y1=min(h-1,(int)max({a.y,b.y,c.y}));
   float l1=sqrt(x*x+y*y),l2=hypot(c.x-b.x,c.y-b.y);
   float d1=abs(D)/(l1+1e-5),d2=abs(D)/(l2+1e-5);
   for (int yy=y0;yy<=y1;yy++)for (int xx=x0;xx<=x1;xx++){
    float r=((xx-a.x)*v-(yy-a.y)*u)/D,s=((yy-a.y)*x-(xx-a.x)*y)/D,t=1-r-s;
    if(min({r,s,t})<-.0001f)continue;
    float z=a.z*t+b.z*r+c.z*s;
    int f=yy*w+xx;
    if(z<depth[f])continue;
    depth[f]=z;
    for(int j=0;j<3;j++)rgba[f*4+j]=rgb[i*3+j];
    rgba[f*4+3]=255;
    bool edge=(s*d1<1.05||t*d2<1.05);
    float L=clamp((z+98)/195,.1f,1.f);
    wire[f*4]=edge?35+L*126:12+L*7;
    wire[f*4+1]=edge?188+L*67:35+L*25;
    wire[f*4+2]=edge?222+L*32:52+L*41;
    wire[f*4+3]=255;
   }
  }
 }
}
