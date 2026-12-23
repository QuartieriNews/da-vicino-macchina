// mano.c: mano e avambraccio come rilievo, stesso tratto d'incisione della maschera. uso: mano TIPO(1 ragazzo,2 professore,3 nonna) GONFIA(0/1) PX_UNITA SS out.raw -> stampa W H
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define F float
static F cl(F x,F a,F b){return x<a?a:x>b?b:x;} static F ss(F a,F b,F x){x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x);} static F mx(F a,F b,F t){return a+(b-a)*t;} static F ga(F x,F s){return expf(-x*x/(2*s*s));}
static F seg(F x,F y,F ax,F ay,F bx,F by,F*tt){F dx=bx-ax,dy=by-ay,t=cl(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy),0,1);*tt=t;return hypotf(x-ax-dx*t,y-ay-dy*t);}
static int T,G; static int mat; // 0 vuoto,1 pelle,2 manica,3 polsino,4 smalto,5 oro,6 perla,7 cerotto
static F sm(F a,F b,F k){if(a<=0)return b;if(b<=0)return a;F m=fmaxf(a,b),d=fabsf(a-b);return m+k*.25f*powf(fmaxf(0,1-d/k),2);}
static F cap(F x,F y,F ax,F ay,F bx,F by,F r0,F r1,F*t){F d=seg(x,y,ax,ay,bx,by,t),r=mx(r0,r1,*t);return d<r?sqrtf(r*r-d*d):0;}
static int PO=0;
static F D[5][6]={{-.300f,-.36f,-.365f,-1.08f,.122f,.098f},{-.100f,-.42f,-.115f,-1.24f,.128f,.102f},{.112f,-.40f,.140f,-1.14f,.124f,.098f},{.305f,-.31f,.395f,-.86f,.104f,.082f},{-.52f,.02f,-.70f,-.40f,.128f,.106f}};
static F H(F x,F y){mat=0;F t,h=0;F g=G?1.42f:1; 
  F c=cap(x,y,-.13f,-.18f,-.06f,.42f,.30f,.27f,&t);F b=cap(x,y,.15f,-.14f,.07f,.42f,.27f,.26f,&t);h=sm(c,b,.16f);
  h=sm(h,cap(x,y,0,.35f,0,3.6f,.268f,.36f,&t),.10f);
  h=sm(h,cap(x,y,-.22f,.38f,-.52f,.02f,.17f,.135f,&t),.10f);
  if(h>0)h=.30f*powf(h/.30f,.62f)*.86f; // dorso piu' piatto
  F un=0;int ud=-1;F utt=0,ud2=0;
  for(int i=0;i<5;i++){F r0=D[i][4]*(G&&i<4?1.22f:1),r1=D[i][5]*(i<4?g:1);F bx=D[i][2]*(G&&i<4?1.10f:1),by=D[i][3]*(G&&i<4?.93f:1);F q=cap(x,y,D[i][0],D[i][1],bx,by,r0,r1,&t);if(q>0){F dx=bx-D[i][0],dy=by-D[i][1],l=hypotf(dx,dy),pe=((x-D[i][0])*dy-(y-D[i][1])*dx)/l,al=((x-D[i][0])*dx+(y-D[i][1])*dy)/l;
      F nc=.17f; F z=q*1.02f+.10f*(i<4?ss(0,.25f,t):0);
      F j1=i<4?.47f*l:.45f*l,j2=i<4?.76f*l:9; z+=.016f*(ga(al-j1,.055f)+ga(al-j2,.045f));if(!(PO&&i<4))for(int k=-1;k<2;k++){z-=.011f*ga(al-j1-k*.032f-pe*pe*k*1.2f,.0075f)*ss(r0*.95f,r0*.3f,fabsf(pe));if(k)z-=.007f*ga(al-j2-k*.02f,.006f)*ss(r0*.8f,r0*.2f,fabsf(pe));}
      F ua=(al-(l-.005f))/(r1*.80f),up=pe/(r1*.62f),uu=powf(fabsf(ua),2.6f)+powf(fabsf(up),2.6f);if(uu<1.25f&&!(G&&i<4)&&!(PO&&i<4)){z-=.012f*ga(uu-1.1f,.12f);if(uu<1.05f){un=1;}}
      F h0=h;h=sm(h,z,.055f); if(z>h0-.02f&&uu<1.05f&&!(G&&i<4)&&!(PO&&i<4))ud=i; if(i<4){h-=.030f*ga(fabsf(pe)-r0*1.02f,.010f)*ss(.10f,.3f,al);} }}
  if(h<=0){ }
  else {mat=1; // nocche, tendini
    for(int i=0;i<4;i++){F kx=D[i][0],ky=D[i][1]+.03f;h+=.034f*expf(-((x-kx)*(x-kx)+(y-ky)*(y-ky))/(2*.055f*.055f));F q=seg(x,y,kx,ky+.06f,kx*.35f,.36f,&t);h+=(T==3?.024f:.014f)*ga(q,.020f)*(1-t*.8f);}
    if(T==3){F q=seg(x,y,-.20f,.02f,.02f,.36f,&t);h+=.016f*ga(q,.013f);q=seg(x,y,.20f,-.02f,.02f,.20f,&t);h+=.014f*ga(q,.012f);h+=.004f*sinf(y*95+sinf(x*22)*2)*ss(.1f,.5f,y);}
    if(ud>=0&&un){mat=(T==3)?4:1;h+=.006f;}
    if(T==2){h-=.006f*ss(.55f,.8f,sinf(x*140+y*60)*sinf(y*47-x*31))*ss(-.2f,.5f,y);}
  }
  // anelli, bracciali
  if(T==2){F q=fabsf((y+.60f)+.12f*(x-.35f));if(h>0&&x>.24f&&q<.038f&&y<-.5f){h+=.045f*sqrtf(1-q*q/(.038f*.038f));mat=5;}}
  if(T==3){F q=PO?9:fabsf(y+.62f);if(h>0&&fabsf(x-.122f)<.112f&&q<.030f&&mat){h+=.035f*sqrtf(1-q*q/(.030f*.030f));mat=5;}F e=PO?9:hypotf(x-.122f,y+.635f);if(e<.058f){h=.30f+sqrtf(.058f*.058f-e*e);mat=6;}
    if(h>0&&fabsf(y-.60f-.10f*x*x*6)<.055f){F u=(x+.36f)/.092f,fu=u-floorf(u)-.5f,v=(y-.60f-.6f*x*x)/.092f;F e2=.25f-fu*fu-v*v;if(e2>0){h+=.07f*sqrtf(e2);mat=6;}}}
  if(T==1){for(int k=0;k<3;k++){F yc=.52f+k*.075f+.45f*x*x,q=fabsf(y-yc);if(h>0&&q<.030f&&mat==1){h+=.026f*sqrtf(1-q*q/(.030f*.030f))+.006f*sinf((x+ (y-yc)*(k&1?1:-1)*1.2f)*85);mat=k==1?5:(k==0?7:4);}}}
  // manica
  F y0=T==2?.80f:.86f; F yy=y-y0-.30f*x*x;
  if(T==2){F r=.375f;if(yy>-.17f&&yy<=.04f&&fabsf(x)<r){F z=sqrtf(r*r-x*x)*.92f+.03f;z-=.012f*ga(yy+.145f,.010f);if(z>h||1){h=z;mat=3;}F e=hypotf(x+.20f,yy+.07f);if(e<.045f){h+=.05f;mat=5;}}
    F r2=.44f+.05f*ss(0,2.4f,yy);if(yy>0&&fabsf(x)<r2){h=sqrtf(r2*r2-x*x)*.95f+.05f;mat=2;h+=.02f*sinf(yy*3.6f+x*5)*ss(.3f,1.f,yy)+.018f*ga(sinf(yy*2.2f-x*3.1f),.22f);h+=.0030f*sinf(x*120+yy*4);for(int k=0;k<3;k++){F e=hypotf(x+.27f,yy-.16f-k*.15f);if(e<.05f){h+=.045f*sqrtf(1-e*e/.0025f)+.01f;mat=5;}}}}
  else {F rc=.40f;F lc=T==1?.34f:.30f;if(yy>0&&yy<lc&&fabsf(x)<rc+.02f*sinf(yy/lc*3.14f)){F r=rc+.02f*sinf(yy/lc*3.14f);h=sqrtf(r*r-x*x)*.92f+.03f;F u=asinf(cl(x/r,-1,1));h+=.026f*powf(fabsf(sinf(u*15.f)),.7f);mat=3;}
    F r2=.50f+.03f*ss(0,2.f,yy)-.07f*ss(.35f,0,yy-lc+.05f);if(yy>=lc&&fabsf(x)<r2){h=sqrtf(r2*r2-x*x)*.92f+.06f;mat=2;if(T==1){h+=.035f*sinf(yy*4.2f+x*4.f+sinf(x*6))*ss(lc,lc+.4f,yy)+.03f*ga(sinf(yy*3.1f-x*4.2f+1),.25f);}else{F u=asinf(cl(x/r2,-1,1))*7.5f,v=yy*9.f;F fu=fabsf(u-floorf(u)-.5f);F w=v+fu*1.5f;F fw=w-floorf(w);h+=.034f*sinf(fw*3.14f)*ss(0,.16f,fu)*1.f;int riga=(int)floorf((yy-lc)/.33f);if(riga%3==1)mat=3;}}}
  if(G&&mat==1){F e1=fabsf((x+.02f)*.75f+(y+.96f)*.66f),e2=fabsf(-(x+.02f)*.66f+(y+.96f)*.75f);if((e1<.052f&&e2<.17f)){h+=.022f;mat=7;}}
  return h;}
int main(int c,char**a){T=atoi(a[1]);G=atoi(a[2]);if(c>6)PO=atoi(a[6]);if(PO){F P[5][6]={{-.285f,-.30f,-.295f,-.40f,.128f,.122f},{-.100f,-.36f,-.102f,-.47f,.134f,.128f},{.092f,-.34f,.096f,-.45f,.128f,.122f},{.262f,-.26f,.272f,-.34f,.110f,.104f},{-.42f,.10f,-.415f,-.36f,.128f,.108f}};memcpy(D,P,sizeof P);}F U=atof(a[3]);int Q=atoi(a[4]);F X0=-1.02f,X1=.80f,Y0=-1.52f,Y1=3.45f;int W=(X1-X0)*U,Hh=(Y1-Y0)*U,NW=W*Q,NH=Hh*Q;F sc=1/(U*Q);F*h=malloc(4l*NW*NH);unsigned char*m=malloc((long)NW*NH);
 for(int j=0;j<NH;j++)for(int i=0;i<NW;i++){h[(long)j*NW+i]=H(X0+(i+.5f)*sc,Y0+(j+.5f)*sc);m[(long)j*NW+i]=mat;}
 F L[3]={-.50f,-.62f,.60f};F ln=sqrtf(L[0]*L[0]+L[1]*L[1]+L[2]*L[2]);for(int k=0;k<3;k++)L[k]/=ln;
 F PEL[4][3][3]={{{0}},{{244,190,142},{221,142,96},{130,62,120}},{{255,219,190},{243,172,140},{150,80,140}},{{252,208,178},{236,160,128},{144,74,134}}};
 F MAN[4][3][3]={{{0}},{{255,205,60},{240,150,40},{170,70,90}},{{78,92,190},{52,58,150},{34,28,96}},{{236,72,120},{196,44,108},{112,24,96}}};
 F POL[4][3][3]={{{0}},{{255,226,130},{244,170,60},{176,80,96}},{{255,250,238},{226,214,226},{150,130,190}},{{255,226,176},{240,180,130},{150,70,120}}};
 F ALT[8][3][3]={{{0}},{{0}},{{0}},{{0}},{{232,42,66},{186,22,66},{106,10,70}},{{255,222,110},{232,160,40},{140,70,60}},{{255,250,236},{226,206,214},{150,120,170}},{{255,236,206},{240,196,160},{170,110,140}}};
 static const F IN[3]={36,13,70};unsigned char*o=malloc(4l*W*Hh);
 #pragma omp parallel for
 for(int J=0;J<Hh;J++)for(int I=0;I<W;I++){F C[3]={0,0,0},A=0;for(int sj=0;sj<Q;sj++)for(int si=0;si<Q;si++){int i=I*Q+si,j=J*Q+sj;long p=(long)j*NW+i;int mm=m[p];
   int R=(int)(.017f/sc);int bordo=0;if(!mm){for(int q=0;q<12&&!bordo;q++){int ii=i+R*cosf(q*.5236f),jj=j+R*sinf(q*.5236f);if(ii>=0&&jj>=0&&ii<NW&&jj<NH&&m[(long)jj*NW+ii])bordo=1;}if(!bordo)continue;}
   A+=1;if(!mm){for(int q=0;q<3;q++)C[q]+=IN[q];continue;}
   F X=X0+(i+.5f)*sc,Y=Y0+(j+.5f)*sc;int i0=i>0?i-1:i,i1=i<NW-1?i+1:i,j0=j>0?j-1:j,j1=j<NH-1?j+1:j;F gx=(h[(long)j*NW+i1]-h[(long)j*NW+i0])/((i1-i0)*sc),gy=(h[(long)j1*NW+i]-h[(long)j0*NW+i])/((j1-j0)*sc);gx=cl(gx,-6,6);gy=cl(gy,-6,6);F nn=1/sqrtf(gx*gx+gy*gy+1),nx=-gx*nn,ny=-gy*nn,nz=nn;
   F dif=nx*L[0]+ny*L[1]+nz*L[2],om=1,hz=h[p];for(int k=1;k<16;k++){F s=k*.013f;int ii=i+(int)(L[0]*s/sc),jj=j+(int)(L[1]*s/sc);if(ii<0||jj<0)break;F dh=h[(long)jj*NW+ii]-(hz+L[2]*s*.95f);if(dh>0)om=fminf(om,1-cl(dh/.035f,0,1));}
   F t=cl(cl(dif,0,1)*mx(.35f,1,om)*.80f+.26f,0,1);
   F fr=310.f/7.2f;F ph=(Y*.94f+X*.34f)*fr+hz*7.f;F lp=fabsf(ph-floorf(ph)-.5f)*2,w=cl((.72f-t)*1.05f,0,.9f),ink=ss(w+.15f,w-.15f,lp)*(t<.74f);F ph2=(X*.80f-Y*.60f)*fr+hz*5.f,lp2=fabsf(ph2-floorf(ph2)-.5f)*2,w2=cl((.34f-t)*1.8f,0,.7f);ink=fmaxf(ink,ss(w2+.15f,w2-.15f,lp2)*(w2>.01f));
   int orlo=0;{int R2=(int)(.0105f/sc);for(int q=0;q<8&&!orlo;q++){int ii=i+R2*cosf(q*.7854f),jj=j+R2*sinf(q*.7854f);if(ii>=0&&jj>=0&&ii<NW&&jj<NH&&m[(long)jj*NW+ii]&&m[(long)jj*NW+ii]!=mm)orlo=1;}}
   F(*P)[3]=mm==1?PEL[T]:mm==2?MAN[T]:mm==3?POL[T]:ALT[mm];F ros=(G&&mm==1)?ss(-.10f,-.62f,Y):0;
   for(int q=0;q<3;q++){static const F RO[3]={246,70,72};F v=mx(P[2][q],P[1][q],ss(.24f,.38f,t));v=mx(v,P[0][q],ss(.50f,.60f,t));v=mx(v,RO[q]*mx(.62f,1.05f,t),ros*.72f);v=mx(v,IN[q],ink*mx(.86f,.6f,t));if(orlo)v=IN[q];C[q]+=v;}}
  unsigned char*p=o+((long)J*W+I)*4;for(int q=0;q<3;q++)p[q]=A>0?cl(C[q]/A,0,255):0;p[3]=A/(Q*Q)*255;}
 FILE*f=fopen(a[5],"wb");fwrite(o,1,4l*W*Hh,f);fclose(f);printf("%d %d\n",W,Hh);return 0;}
