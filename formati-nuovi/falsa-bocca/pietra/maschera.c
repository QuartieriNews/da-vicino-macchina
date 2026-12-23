// maschera.c: la Bocca della Verita' come rilievo calcolato (campo di altezze) e reso a tratto d'incisione. uso: maschera W SS bocca ciglio sospetto out.raw
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define F float
static F cl(F x,F a,F b){return x<a?a:x>b?b:x;} static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);} static F mx(F a,F b,F t){return a+(b-a)*t;}
static F ga(F x,F s){return expf(-x*x/(2*s*s));}
static F hs(int x,int y){unsigned h=x*374761393u+y*668265263u;h=(h^(h>>13))*1274126177u;return ((h^(h>>16))&0xffff)/65535.f;}
static F no(F x,F y){int i=floorf(x),j=floorf(y);F u=x-i,v=y-j;u=u*u*(3-2*u);v=v*v*(3-2*v);return mx(mx(hs(i,j),hs(i+1,j),u),mx(hs(i,j+1),hs(i+1,j+1),u),v);}
static F fb(F x,F y){return .5f*no(x,y)+.25f*no(x*2.1f,y*2.1f)+.125f*no(x*4.3f,y*4.3f)+.0625f*no(x*8.7f,y*8.7f);}
static F seg(F x,F y,F ax,F ay,F bx,F by,F*tt){F dx=bx-ax,dy=by-ay,t=cl(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy),0,1);if(tt)*tt=t;return hypotf(x-ax-dx*t,y-ay-dy*t);}
static F M,B,S; // bocca 0..1, ciglio -1..1, sospetto 0..1 (occhi stretti)
#define YM .355f
static F buco; // 0 = pieno, 1 = foro
static F H(F X,F Y){F r=hypotf(X,Y);F x=X,y=Y;buco=0;
  // mandibola: sotto la bocca tutto scende
  F giu=.175f*M,su=.045f*M; if(y>YM&&giu>0){F t=cl((Y-YM)/(2.0f*giu),0,1);y=Y-giu*(t*(2-t))*ss(.99f,.74f,Y);} else if(y<=YM){F f=ss(.0f,YM,y);y+=su*f;}
  F ax=fabsf(x),h=0; 
  h+=.10f*ss(1.0f,.965f,r); h+=.055f*ss(.90f,.925f,r)*ss(1.0f,.975f,r); h-=.05f*ga(r-.885f,.014f); // disco, orlo, solco
  F ex=x/.60f,ey=(y-.02f)/.72f,e2=ex*ex+ey*ey,vol=e2<1?sqrtf(1-e2):0; h+=.36f*vol;
  // capelli e barba: ciocche a raggiera
  F re=sqrtf(e2),th=atan2f(x,-(y-.05f)); F ci=ss(.80f,.96f,re)*ss(.90f,.86f,r); 
  {F at=fabsf(th),tw=at+.16f*sinf(re*6.f-1.2f)+.10f*sinf(at*2);F w=fabsf(sinf(tw*9.f));F w2=.5f+.5f*sinf(tw*54.f);h+=ci*(.105f*powf(w,.6f)+.016f*w2);}
  // fronte: ciocche che scendono dal centro
  if(y<-.36f){F k=ss(-.36f,-.50f,y+.08f*ax*2);F w=fabsf(sinf((ax*13.f+ (y+.5f)*3.5f)));h+=k*(.075f*powf(w,.6f)+.012f*sinf(ax*70+y*20));}
  // barba sotto la bocca
  if(y>.48f){F k=ss(.47f,.56f,y)*ss(.62f,.40f,ax);F w=fabsf(sinf(ax*15.f+sinf(y*13.f)*.55f));h+=k*(.10f*powf(w,.6f)+.014f*sinf(ax*80+y*26));}
  // arcate sopracciliari
  F by=-.255f+.10f*B*(.30f-ax)/.30f-.055f*sinf(cl((ax-.06f)/.42f,0,1)*3.14f)+.035f*S; h+=.135f*ga(y-by,.042f)*ss(.02f,.10f,ax)*ss(.50f,.38f,ax); h+=.03f*ga(y-by,.03f)*sinf(ax*90+y*40)*ss(.04f,.12f,ax)*ss(.48f,.36f,ax);
  h-=.055f*ga(ax-.045f,.012f)*ga(y+.27f,.05f)*(.4f+fmaxf(0,B)); // rughe in mezzo
  h-=.035f*ga(sinf((y+.36f)*52.f)*.02f,.006f)*ss(-.44f,-.40f,y)*ss(-.31f,-.35f,y)*ss(.34f,.2f,ax);
  // orbite e occhi
  F ox=(ax-.235f),oy=(y+.115f); h-=.10f*expf(-(ox*ox/(2*.095f*.095f)+oy*oy/(2*.065f*.065f)));
  F ap=mx(.058f,.022f,S),ei=(ox*ox)/(.092f*.092f)+(oy*oy)/(ap*ap); h+=.055f*ga(sqrtf(ei)-1.22f,.17f); if(ei<1){buco=ss(1,.86f,ei);}
  // naso
  F tt,d=seg(ax,y,0,-.24f,0,.13f,&tt),rn=mx(.045f,.082f,tt); if(d<rn*1.9f){h+=.20f*mx(.55f,1,tt)*sqrtf(fmaxf(0,1-(d/(rn*1.9f))*(d/(rn*1.9f))));}
  h+=.085f*expf(-((ax-.088f)*(ax-.088f)/(2*.034f*.034f)+(y-.145f)*(y-.145f)/(2*.034f*.034f)));
  {F n=((ax-.052f)*(ax-.052f))/(.026f*.026f)+((y-.187f)*(y-.187f))/(.017f*.017f);if(n<1)buco=fmaxf(buco,ss(1,.7f,n));h-=.03f*expf(-n*.5f);}
  // zigomi, solco naso-labbra
  h+=.095f*expf(-((ax-.335f)*(ax-.335f)/(2*.105f*.105f)+(y-.06f)*(y-.06f)/(2*.085f*.085f))); {F q=seg(ax,y,.13f,.12f,.315f,.31f,0);h-=.05f*ga(q,.018f);}
  // baffi
  {F q=seg(ax,y,.03f,.255f,.20f,.262f,&tt),q2=seg(ax,y,.20f,.262f,.405f,.40f,&tt);F w1=.052f,w2=mx(.052f,.016f,tt);F b=0;if(q<w1)b=sqrtf(1-(q/w1)*(q/w1));if(q2<w2)b=fmaxf(b,sqrtf(1-(q2/w2)*(q2/w2)));if(b>0){h+=.095f*b;h+=.016f*b*sinf((y*1.6f-ax*.55f)*115.f);}}
  // bocca: foro vero in coordinate schermo
  {F yc=YM+(giu-su)*.5f,hh=.020f+(giu+su)*.5f,hw=.265f+.02f*M,u=ax/hw,v=(Y-yc)/hh,q=powf(u,2.6f)+powf(fabsf(v),2.2f);F dd=powf(q,.42f);h+=.075f*ga(dd-1.16f,.13f)*ss(.44f,.30f,ax);if(q<1)buco=fmaxf(buco,ss(1,.90f,q));}
  // crepa e scheggiature
  {F q=1;static const F C[]={-.97f,-.10f,-.80f,-.06f,-.70f,-.13f,-.55f,-.09f,-.46f,-.15f,-.36f,-.12f};for(int i=0;i<5;i++)q=fminf(q,seg(X,Y,C[2*i],C[2*i+1],C[2*i+2],C[2*i+3],0));h-=.05f*ga(q,.0065f);q=1;static const F D[]={.40f,.90f,.44f,.74f,.38f,.66f,.43f,.55f};for(int i=0;i<3;i++)q=fminf(q,seg(X,Y,D[2*i],D[2*i+1],D[2*i+2],D[2*i+3],0));h-=.045f*ga(q,.006f);}
  h+=.020f*(fb(X*9+3,Y*9+7)-.45f)+.007f*(no(X*70,Y*70)-.5f); {F p=fb(X*5+31,Y*5+11);if(p>.60f)h-=.05f*ss(.60f,.68f,p);}
  return h;}
int main(int c,char**a){int W=atoi(a[1]),Q=atoi(a[2]),N=W*Q;M=atof(a[3]);B=atof(a[4]);S=atof(a[5]);F sc=2.10f/N;F*h=malloc(4*N*N),*bu=malloc(4*N*N),*bl=malloc(4*N*N),*t1=malloc(4*N*N);
 for(int j=0;j<N;j++)for(int i=0;i<N;i++){F X=(i+.5f)*sc-1.05f,Y=(j+.5f)*sc-1.05f;h[j*N+i]=hypotf(X,Y)<1.01f?H(X,Y):0;bu[j*N+i]=hypotf(X,Y)<1?buco:0;}
 int R=N*.028f;for(int j=0;j<N;j++){double s=0;for(int i=-R;i<N;i++){if(i+R<N)s+=h[j*N+i+R];if(i-R-1>=0)s-=h[j*N+i-R-1];if(i>=0)t1[j*N+i]=s/(2*R+1);}}
 for(int i=0;i<N;i++){double s=0;for(int j=-R;j<N;j++){if(j+R<N)s+=t1[(j+R)*N+i];if(j-R-1>=0)s-=t1[(j-R-1)*N+i];if(j>=0)bl[j*N+i]=s/(2*R+1);}}
 F L[3]={-.50f,-.62f,.60f};F ln=sqrtf(L[0]*L[0]+L[1]*L[1]+L[2]*L[2]);for(int k=0;k<3;k++)L[k]/=ln;
 static const F PA[3]={250,229,192},SA[3]={231,178,140},VI[3]={128,78,164},IN[3]={36,13,70},OR[3]={255,196,72};
 unsigned char*o=malloc(W*W*4);
 #pragma omp parallel for
 for(int J=0;J<W;J++)for(int I=0;I<W;I++){F C[3]={0,0,0},A=0;for(int sj=0;sj<Q;sj++)for(int si=0;si<Q;si++){int i=I*Q+si,j=J*Q+sj;F X=(i+.5f)*sc-1.05f,Y=(j+.5f)*sc-1.05f,r=hypotf(X,Y);if(r>1)continue;A+=1;
   int i0=i>0?i-1:i,i1=i<N-1?i+1:i,j0=j>0?j-1:j,j1=j<N-1?j+1:j;F gx=(h[j*N+i1]-h[j*N+i0])/((i1-i0)*sc),gy=(h[j1*N+i]-h[j0*N+i])/((j1-j0)*sc);F nn=1/sqrtf(gx*gx+gy*gy+1),nx=-gx*nn,ny=-gy*nn,nz=nn;
   F dif=nx*L[0]+ny*L[1]+nz*L[2];F om=1,hz=h[j*N+i];for(int k=1;k<20;k++){F s=k*.0085f;int ii=i+(int)(L[0]*s/sc),jj=j+(int)(L[1]*s/sc);if(ii<0||jj<0||ii>=N||jj>=N)break;F dh=h[jj*N+ii]-(hz+L[2]*s*.95f);if(dh>0)om=fminf(om,1-cl(dh/.022f,0,1));}
   F ao=cl(1+(hz-bl[j*N+i])*7.f,.35f,1.25f);F t=cl(dif,0,1)*mx(.25f,1,om)*.84f+.23f;t*=ao;t=cl(t,0,1);F rim=cl(nx*.75f+ny*.45f-.15f,0,1);
   F pw=1.f/W*2.1f; F fr=92.f; F ph=(Y+.10f*sinf(X*3))*fr+hz*24.f; F lp=fabsf(ph-floorf(ph)-.5f)*2; // 0 al centro della riga
   F w=cl((.84f-t)*.98f,0,.93f);F ink=ss(w+.13f,w-.13f,lp); if(t>.84f)ink=0; F ph2=(X*.72f-Y*.70f)*fr*.92f+hz*17.f;F lp2=fabsf(ph2-floorf(ph2)-.5f)*2,w2=cl((.36f-t)*1.7f,0,.8f);ink=fmaxf(ink,ss(w2+.13f,w2-.13f,lp2)*(w2>0.01f));
   F k[3];for(int q=0;q<3;q++){F v=mx(VI[q],SA[q],ss(.26f,.40f,t));v=mx(v,PA[q],ss(.50f,.62f,t));v=mx(v,OR[q],ss(.35f,.75f,rim)*.65f*(1-ss(.5f,.7f,t)));v=mx(v,IN[q],ink*mx(.92f,.72f,t));F bb=bu[j*N+i];v=mx(v,IN[q]*.55f,bb);if(r>.988f)v=IN[q];k[q]=v;}
   for(int q=0;q<3;q++)C[q]+=k[q];}
  unsigned char*p=o+(J*W+I)*4;for(int q=0;q<3;q++)p[q]=A>0?cl(C[q]/A,0,255):0;p[3]=A/(Q*Q)*255;}
 FILE*f=fopen(a[6],"wb");fwrite(o,1,W*W*4,f);fclose(f);return 0;}
