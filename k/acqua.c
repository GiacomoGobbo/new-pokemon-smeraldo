typedef unsigned char u8;typedef unsigned short u16;typedef unsigned u32;
struct A{const void*const*fr;void*dst;u16 size;u8 per,fase,n,pad;};      /* fotogrammi, tessere, periodo */
#define ADD(s,d,z) ((void(*)(const void*,void*,u16))0x80a0995)(s,d,z)
extern const struct A anim[];
static void run(int i,u16 t){const struct A*a=&anim[i];u32 q=0;while(t>=a->per){t-=a->per;q++;}
 if(t!=a->fase)return;while(q>=a->n)q-=a->n;ADD(a->fr[q],a->dst,a->size);}
static void prim(u16 t){run(0,t);run(1,t);run(2,t);}
#define S(k) static void c##k(u16 t){run(k,t);} void i##k(void){*(u16*)0x3000f3a=0;*(u16*)0x3000f3c=max[k];*(void(**)(u16))0x3000f44=c##k;}
static const u16 max[]={0,0,0,120,160,256,240,256};
S(3)S(4)S(5)S(6)S(7)
void i0(void){*(u16*)0x3000f36=0;*(u16*)0x3000f38=640;*(void(**)(u16))0x3000f40=prim;}
