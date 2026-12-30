typedef unsigned char u8;typedef unsigned short u16;typedef unsigned u32;typedef short s16;typedef signed char s8;
#define FN(r,a,...) ((r(*)(__VA_ARGS__))((a)|1))
#define LZV FN(void,0x82e8018,const void*,void*)
#define MANAGED FN(void,0x819958c,u8,const void*,u16,u16,u8)
#define FREETMP FN(u8,0x8199540,void)
#define LOADPAL FN(void,0x80a194c,const void*,u16,u16)
#define FLAG FN(u8,0x809d7a4,u16)
#define CREATE FN(u8,0x8006df4,const void*,s16,s16,u8)
#define DESTROY FN(void,0x80070e8,void*)
#define STARTANIM FN(void,0x80081a8,void*,u8)
#define PLAYSE FN(void,0x82e10bc,u16)
#define REG (*(volatile u8*)0x203f7f0)
#define RM (*(u8**)0x203a144)
#define FM (*(u8**)0x203a148)
#define U16(p) (*(u16*)(p))
#define PTR(p) (*(u8**)(p))
struct T{const void*tiles,*map,*pal;const u8*lay;};
extern const struct T tabs[];       /* 1..4 */
extern const u8 secreg[256];        /* regione di ogni sezione */
extern const u8 flyidx[256];        /* 0 o indice+1 */
struct D{u8 g,m;s16 x,y;u8 sec,reg;};
extern const struct D dst[];extern const u8 ndst;
extern const u8 hoenn_lay[];
#define VIS(i) FLAG(0x2890+(i))
static int here(void){u8*sb=*(u8**)0x3005d8c;return sb[4]<34?0:secreg[*(u8*)(0x2037318+0x14)];}
/* nomi della regione: voce e intestazione del PokéNav, descrizione, mappa al muro (0 Hoenn, 1 Kanto, 2 Settipelago) */
struct N{const void*opt,*head;const u8*desc,*tit;};
extern const struct N nomi[];
#define TITOLO ((u8*)0x203f760)
#define DESCR ((u8*)0x203f770)
static const struct N*nome(void){int g=here();const struct N*n=&nomi[g>1?2:g];int i;
 for(i=0;i<12;i++)TITOLO[i]=n->tit[i];
 for(i=0;i<63;i++)DESCR[i]=n->desc[i];
 return n;}
struct SH{const void*d;u16 size,tag;};
#define SHEET FN(u16,0x8034534,const void*)
void h_opz(void){struct SH s;s.d=nome()->opt;s.size=0x3400;s.tag=3;SHEET(&s);SHEET((void*)0x861ccf0);FN(void,0x81c7464,const void*)((void*)0x861ccf8);}
void h_testa(u32 id){struct SH s;u8*m,*p;u32 t;if(id>5)return;
 {const struct SH*q=(const struct SH*)0x861c590+id;s.d=q->d;s.size=q->size;s.tag=q->tag;}if(id>3)s.d=nome()->head;
 m=FN(u8*,0x81c7144,u32)(0);
 LOADPAL((u8*)0x8dc80d4+s.tag*32,0x100+(FN(u8,0x8008804,u16)(1)<<4),0x20);
 FN(void,0x82e801c,const void*,void*)(s.d,(void*)0x201c000);
 t=FN(u16,0x8008620,u16)(2);
 FN(int,0x8000e68,const void*,void*,u16,u32)((void*)0x201c000,(void*)(0x6010000+t*32),*(const u32*)s.d>>8,1);
 p=PTR(m+0x20);U16(p+4)=(U16(p+4)&0xfc00)|((t+s.size)&0x3ff);U16(p+0x24)=id>3?56:64;}
int c_load(void){u8*r=RM;int s=r[0x79],m=r[0x83],g;
 if(s==0){REG=here();nome();}
 g=REG;if(!g||s>2)return 0;
 if(s==0){if(m)MANAGED(r[0x80],tabs[g].tiles,0,0,0);else LZV(tabs[g].tiles,(void*)0x6008000);}
 else if(s==1){if(m){if(FREETMP())return 1;MANAGED(r[0x80],tabs[g].map,0,0,1);}else LZV(tabs[g].map,(void*)0x600e000);}
 else{if(FREETMP())return 1;LOADPAL(tabs[g].pal,0x70,0x60);}
 r[0x79]++;return 1;}
static u32 cell(const u8*l,u32 x,u32 y){x=(u16)x;y=(u16)(y-2);if(y>14||x==0||x>28)return 0xd5;return l[y*28+x-1];}
u32 c_sec(u32 x,u32 y){int g=REG;return cell(g&&g<5?tabs[g].lay:hoenn_lay,x,y);}
u32 c_dexsec(u32 x,u32 y){return cell(hoenn_lay,x,y);}
int c_type(u32 sec){int i;if(sec>=0xc5||!secreg[sec])return -1;i=flyidx[sec];if(!i)return 1;return VIS(i-1)?2:3;}
void c_dexinit(u8*map){RM=map;FN(void,0x81234bc,void)();U16(map+0x74)=here()?60:U16(map+0x54);U16(map+0x76)=U16(map+0x56);}
int c_icons(void){int i,g=REG;if(!g)return 0;
 for(i=0;i<ndst;i++)if(dst[i].reg==g){const u8*e=(const u8*)(0x859dee8+8*dst[i].sec);u8 id=CREATE((void*)0x859e9e8,(e[0]+1)*8+4,(e[1]+2)*8+4,10);
  if(id!=64){u8*s=(u8*)0x2020630+0x44*id;int v=VIS(i);if(v)*(u32*)(s+0x1c)=0x81248cd;STARTANIM(s,v?0:3);U16(s+0x2e)=dst[i].sec;}}
 return 1;}
int c_outline(void){return REG!=0;}
static int open(int g){int i;if(!g)return 1;for(i=0;i<ndst;i++)if(dst[i].reg==g&&VIS(i))return 1;return 0;}
int c_input(void){u16 k=*(u16*)(0x30022c0+0x2e);u8*r=RM,*s;int g=REG,i,h=here();
 if(!(k&4)||U16(FM+4))return 0;
 if(r[0x7a])return 0;
 for(i=0;i<5;i++){g=g==4?0:g+1;if(open(g)||g==h)break;}
 if(g==REG)return 0;
 PLAYSE(5);REG=g;
 for(i=0;i<64;i++){s=(u8*)0x2020630+0x44*i;if((s[0x3e]&1)&&*(u32*)(s+0x14)==0x859e9e8)DESTROY(s);}
 LZV(g?tabs[g].tiles:(void*)0x859c140,(void*)0x6008000);LZV(g?tabs[g].map:(void*)0x859cea4,(void*)0x600e000);LOADPAL(g?tabs[g].pal:(void*)0x859c100,0x70,0x60);
 if(g==h){U16(r+0x54)=U16(r+0x74);U16(r+0x56)=U16(r+0x76);}
 else{const u8*e=(const u8*)0x859dee8+8*8;if(g)for(i=0;i<ndst;i++)if(dst[i].reg==g&&VIS(i)){e=(const u8*)(0x859dee8+8*dst[i].sec);break;}
  U16(r+0x54)=e[0]+1;U16(r+0x56)=e[1]+2;}
 s=PTR(r+0x1c);if(s){U16(s+0x20)=U16(r+0x54)*8+4;U16(s+0x22)=U16(r+0x56)*8+4;}
 s=PTR(r+0x20);if(s)U16(s+0x20)=g==h?U16(r+0x74)*8+4:300;
 U16(r)=c_sec(U16(r+0x54),U16(r+0x56));r[2]=FN(u8,0x8123968,u16)(U16(r));FN(void,0x812417c,void*,u16,u16)(r+4,U16(r),16);FN(void,0x8123bc0,void)();
 FN(void,0x81246e4,void)();FN(void,0x81247f4,void)();FN(void,0x8124514,void)();return 1;}
int c_go(u32 sec){int i=sec<0xc5&&secreg[sec]?flyidx[sec]:0;const struct D*d;u8*w=(u8*)0x20322e4;if(!i)return 0;d=&dst[i-1];w[0]=d->g;w[1]=d->m;w[2]=0xff;U16(w+4)=d->x;U16(w+6)=d->y;return 1;}
#define N __attribute__((naked))
N void h_load(void){asm("push {r4,r5,lr}\nsub sp,#0xc\nbl c_load\ncmp r0,#0\nbeq 1f\nadd sp,#0xc\nmov r0,#1\npop {r4,r5}\npop {r1}\nbx r1\n1: ldr r0,=0x203a144\nldr r0,[r0]\nldr r1,=0x81229c9\nbx r1\n.ltorg");}
N void h_type(void){asm("push {lr}\nlsl r0,#16\nlsr r0,#16\nmov r1,r0\npush {r0}\nbl c_type\npop {r1}\ncmp r0,#0\nblt 1f\npop {r1}\nbx r1\n1: mov r0,r1\ncmp r0,#9\nldr r2,=0x8123973\nbx r2\n.ltorg");}
N void h_icons(void){asm("push {lr}\nbl c_icons\npop {r1}\nmov lr,r1\ncmp r0,#0\nbeq 1f\nbx lr\n1: push {r4,r5,r6,r7,lr}\nmov r7,sl\nmov r6,r9\nmov r5,r8\nldr r0,=0x81246ed\nbx r0\n.ltorg");}
N void h_input(void){asm("push {r4,lr}\nbl c_input\ncmp r0,#0\nbeq 1f\npop {r4}\npop {r0}\nbx r0\n1: ldr r0,=0x203a148\nldr r0,[r0]\nldrh r0,[r0,#4]\nldr r1,=0x812497d\nbx r1\n.ltorg");}
N void h_go(void){asm("ldrh r0,[r1,#8]\npush {r0,r1}\nbl c_go\nmov r2,r0\npop {r0,r1}\ncmp r2,#0\nbeq 1f\nldr r1,=0x8124b0b\nbx r1\n1: ldr r2,=0xa72\ncmp r0,#0xf\nbeq 2f\nbgt 3f\nldr r3,=0x8124a73\nbx r3\n2: ldr r3,=0x8124aa9\nbx r3\n3: ldr r3,=0x8124a7d\nbx r3\n.ltorg");}
N void h_out(void){asm("push {lr}\nbl c_outline\npop {r1}\nmov lr,r1\ncmp r0,#0\nbeq 1f\nbx lr\n1: push {r4,r5,r6,r7,lr}\nmov r7,sl\nmov r6,r9\nmov r5,r8\nldr r0,=0x81247fd\nbx r0\n.ltorg");}
