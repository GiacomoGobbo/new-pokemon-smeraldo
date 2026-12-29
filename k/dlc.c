/* Episodio Deoxys: filmati di partenza e di ritorno (codice e grafica originali) */
typedef unsigned char u8;typedef unsigned short u16;typedef unsigned u32;typedef short s16;typedef signed char s8;
#define R16(a) (*(volatile u16*)(0x4000000+(a)))
#define FN(r,a,...) ((r(*)(__VA_ARGS__))((a)|1))
#define PLAYSE FN(void,0x82e10bc,u16)
struct I{const void*t;u32 nt;const u16*m;u32 nm;const u16*p;};
extern const struct I img[];               /* 0 rampa, 1 cielo, 2 stelle, 3 terra */
extern const struct I tit[];               /* 0 titolo, 1 fine */
extern const u32 ot[];extern const u16 op[];
struct P{s16 x,y,vx,vy,t,k;};
static void cp(volatile u32*d,const u32*s,u32 n){n>>=2;while(n--)*d++=*s++;}
static void fr(volatile u32*d,u32 v,u32 n){n>>=2;while(n--)*d++=v;}
struct Z{u16 o[512];struct P p[40];u32 sd;int tm;u16 ho,vo;u8 sk,tl;};
static int rnd(struct Z*z,int n){z->sd=z->sd*1103515245+12345;return (int)((z->sd>>16)&0x7fff)*n>>15;}
static void put(struct Z*z,int i,int x,int y,int sh,int sz,int t,int pl,int af){
 u16*o=z->o+4*i;
 if(x<=-128||x>=240||y<=-128||y>=160){o[0]=0x200;return;}
 o[0]=(y&255)|sh<<14|(af?0x300:0);o[1]=(x&511)|sz<<14;o[2]=t|1<<10|pl<<12;}
static void clr(struct Z*z){int i;for(i=0;i<128;i++)z->o[4*i]=0x200;}
static const u8 sn[17]={0,25,50,74,98,120,142,162,180,197,212,225,236,244,250,254,255};
static int sine(int a){int q;a&=63;q=a&15;if(a<16)return sn[q];if(a<32)return sn[16-q];if(a<48)return -sn[q];return -sn[16-q];}
/* un fotogramma; 1 se si salta con START o B */
static int fm(struct Z*z){
 int k;
 while(R16(6)>=160);
 while(R16(6)<160);
 cp((void*)0x7000000,(u32*)z->o,1024);R16(0x10)=z->ho;R16(0x12)=z->vo;
 z->tm++;k=~R16(0x130)&10;if(!k)z->sk=1;return z->sk&&k&&z->tm>20;}
static void bl(int w,int v){R16(0x50)=(w?0x80:0xc0)|0x3f;R16(0x54)=v<0?0:v>16?16:v;}
static void load(const struct I*i,int big){
 R16(0)=0x80;cp((void*)0x6000000,i->t,i->nt);cp((void*)0x600e000,(u32*)i->m,i->nm);cp((void*)0x5000000,(u32*)i->p,480);
 R16(8)=0x80|28<<8|1|(big?0x8000:0);R16(0)=0x1140;}
static void title(const struct I*i){cp((void*)0x600c000,i->t,i->nt);cp((void*)0x600f000,(u32*)i->m,i->nm);R16(0xa)=3<<2|30<<8;R16(0x14)=0;R16(0x16)=0;}
static void tcol(int v){v=v<0?0:v>31?31:v;if(R16(0)&0x100)R16(0)=v?0x1340:0x1140;*(volatile u16*)0x50001e2=v*0x421;*(volatile u16*)0x50001e4=(v>>2)|(v>>1)<<5|(v*5>>3)<<10;}
static void rocket(struct Z*z,int x,int y,int fl){
 put(z,0,x,y,2,3,0,0,0);put(z,1,x,y+64,0,2,32,0,0);
 if(fl)put(z,2,x,y+84,0,2,112+16*(z->tm>>2&1),2,0);else z->o[8]=0x200;}
static void aff(struct Z*z,int i,int cx,int cy,int sc,int an){
 int q=65536/(sc<8?8:sc),s=sine(an)*q>>8,c=sine(an+16)*q>>8;
 z->o[3]=c;z->o[7]=s;z->o[11]=-s;z->o[15]=c;put(z,i,cx-64,cy-64,0,3,48,1,1);}
static void puff(struct Z*z,int x,int y,int vx,int vy){int i;for(i=0;i<24;i++)if(!z->p[i].t){struct P*p=z->p+i;p->x=x*16;p->y=y*16;p->vx=vx;p->vy=vy;p->t=44;return;}}
static void puffs(struct Z*z,int dy){int i;for(i=0;i<24;i++){struct P*p=z->p+i;if(p->t){p->t--;p->x+=p->vx;p->y+=p->vy+dy;put(z,8+i,(p->x>>4)-16,(p->y>>4)-16,0,2,144,p->t>26?2:3,0);if(p->t<10&&(p->t&1))z->o[4*(8+i)]=0x200;}else z->o[4*(8+i)]=0x200;}}
static void start(struct Z*z){
 R16(0)=0x80;
 *(volatile u16*)0x40000ba=0;*(volatile u16*)0x40000ba=0;R16(0x40)=0;R16(0x4c)=0;
 fr((void*)z,0,sizeof(struct Z));z->sd=0x1234567;clr(z);cp((void*)0x6010000,ot,192*32);cp((void*)0x5000200,(u32*)op,128);tcol(0);}
static void fine(struct Z*z){
 int i;clr(z);bl(0,16);fm(z);R16(0)=0;fr((void*)0x5000000,0,1024);fr((void*)0x2037714,0,0x800);fr((void*)0x7000000,0x200,1024);
 R16(0x50)=0;R16(0x54)=0;R16(0x10)=R16(0x12)=R16(0x14)=R16(0x16)=0;(void)i;}
#define F(z) do{if(fm(z))return;}while(0)
static void lancio(struct Z*z){
 int t,v=0,y=32*16;
 load(img,0);
 for(t=0;t<400;t++){
  if(t<=16)bl(0,16-t);
  if(t==70||t==110||t==150||t==190)PLAYSE(234);
  if(t>=70&&(t&1)){puff(z,112+rnd(z,16),118,rnd(z,2)?14+rnd(z,20):-14-rnd(z,20),-rnd(z,8));}
  if(t>=150){v+=1;y-=v/3;}
  z->ho=t>=70?rnd(z,3)-1:0;puffs(z,0);rocket(z,104+(t>=70&&t<150?rnd(z,2):0),y>>4,t>=120);
  if((y>>4)<-104)break;F(z);}
 for(t=0;t<=16;t++){bl(1,t);F(z);}
 load(img+1,1);title(tit);z->ho=0;z->vo=352;clr(z);for(t=0;t<24;t++)z->p[t].t=0;
 y=170*16;
 for(t=0;t<470;t++){
  int s=t<60?t:60;
  if(t<=16)bl(1,16-t);
  if(t%45==0&&t<280)PLAYSE(234);
  if(t<330){int q=330-t;z->vo=t<330?352*q/330:0;}else z->vo=0;
  if(t<60)y+=((40*16)-y)/14;else if(t>215)y-=(t-215)/2;
  if((y>>4)>-60&&(t&3)==0)puff(z,120,(y>>4)+104,rnd(z,9)-4,38);
  puffs(z,s/8);
  if((y>>4)>-120)rocket(z,104+(t>>3&1),y>>4,1);else z->o[0]=z->o[4]=z->o[8]=0x200;
  tcol(t<300?0:t<332?t-300:t>430?31-(t-430):31);
  if(t==300)PLAYSE(206);
  F(z);}
 for(t=0;t<=16;t++){bl(0,t);F(z);}
 load(img+2,0);z->vo=0;clr(z);y=170*16;
 for(t=0;t<300;t++){
  int sc=16+t*t/190;
  if(t<=16)bl(0,16-t);
  if(t>270)bl(1,(t-270)*16/28);
  if(t%64==20)PLAYSE(184);
  if(t>160&&t%40==0)PLAYSE(234);
  z->ho=t>200?rnd(z,3)-1:0;z->vo=-(t>>3);
  if(t>60)y+=((112*16)-y)/40;
  rocket(z,104,y>>4,1);sc+=(t%64<20?10-(t%64)/2:0);
  aff(z,4,120,40+t/12,sc>500?500:sc,t>>3);
  /* il cristallo pulsa */
  ((volatile u16*)0x5000220)[13]=t%64<10?0x7fff:op[29];
  F(z);}
 for(t=0;t<=16;t++){bl(1,16);F(z);}
}
static void ritorno(struct Z*z){
 int t,i,n=0;
 load(img+3,0);title(tit+1);
 for(t=0;t<760;t++){
  if(t<=16)bl(0,16-t);
  if(t<200){
   int e=t<70?0:t-70;
   z->ho=t>90?rnd(z,3)-1:0;if(t%36==0)PLAYSE(234);
   rocket(z,130+t/2+e*e/60,60-t/8,1);
   aff(z,4,100,44+t/10,300+(t%24<8?8-t%24:0)*2,t>>3);
   ((volatile u16*)0x5000220)[13]=t%24<8?0x7fff:op[29];
   if(t>=180)bl(1,(t-180)*16/19);
  }else if(t<240){
   if(t==200){PLAYSE(215);clr(z);z->ho=0;for(i=0;i<40;i++){struct P*p=z->p+i;int a=rnd(z,64),s=10+rnd(z,40);p->x=100*16;p->y=64*16;p->vx=sine(a)*s>>7;p->vy=sine(a+16)*s>>7;p->t=1;p->k=rnd(z,3);}}
   bl(1,16-(t-200)/2);
  }
  if(t>=200&&t<330)for(i=0;i<40;i++){struct P*p=z->p+i;p->x+=p->vx;p->y+=p->vy;if(t>300&&(t^i)&1)z->o[4*(i+8)]=0x200;else put(z,8+i,(p->x>>4)-8,(p->y>>4)-8,0,1,176+4*p->k,1,0);}
  if(t==330){for(i=0;i<40;i++)z->p[i].t=0;clr(z);}
  if(t>=330){
   if(t%5==0&&t<700){struct P*p=z->p+(n++%40);p->x=(60+rnd(z,300))*16;p->y=(-30-rnd(z,20))*16;p->vx=48+rnd(z,40);p->t=1;if(n%6==0)PLAYSE(206);}
   for(i=0;i<40;i++){struct P*p=z->p+i;if(p->t){p->x-=p->vx;p->y+=p->vx;if((p->y>>4)>150-(i&31))p->t=0;}
    if(p->t)put(z,8+i,p->x>>4,p->y>>4,0,2,160,2+(i&1),0);else z->o[4*(8+i)]=0x200;}
   tcol(t<430?0:t<492?(t-430)/2:31);
  }
  if(t>740)bl(0,(t-740)*16/19);
  F(z);}
}
#define ZZ ((struct Z*)0x201c000)       /* gDecompressionBuffer: libero mentre lo schermo e' nero */
static void go(int w){
 u32*vb=(u32*)(0x30022c0+0xc),o=*vb;*vb=0;
 start(ZZ);if(w)ritorno(ZZ);else lancio(ZZ);fine(ZZ);*vb=o;}
void f_lancio(void){go(0);}
void f_ritorno(void){go(1);}
