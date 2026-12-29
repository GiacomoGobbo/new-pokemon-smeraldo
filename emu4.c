#include <stdio.h>
#include <stdlib.h>
#include <mgba/flags.h>
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <mgba/core/log.h>
#include <mgba/internal/arm/arm.h>
#include <mgba/internal/arm/isa-inlines.h>
#include <mgba-util/vfs.h>
#include <string.h>
static void nolog(struct mLogger*l,int c,enum mLogLevel v,const char*f,va_list a){}
static struct mLogger L={.log=nolog};
#include <mgba/internal/gba/gba.h>
int vel=0;void e_vel(int v){vel=v;}static struct mCore*c;static color_t fb[240*160];
int e_open(const char*p){mLogSetDefaultLogger(&L);c=mCoreFind(p);if(!c)return 1;c->init(c);mCoreInitConfig(c,NULL);c->setVideoBuffer(c,fb,240);if(!mCoreLoadFile(c,p))return 2;c->reset(c);return sizeof(color_t);}
void e_run(int n,int k){c->setKeys(c,k);while(n--){if(vel)((struct GBA*)c->board)->video.frameskipCounter=50;c->runFrame(c);}}
void*e_fb(){return fb;}
unsigned r8(unsigned a){return c->busRead8(c,a);}unsigned r16(unsigned a){return c->busRead16(c,a);}unsigned r32(unsigned a){return c->busRead32(c,a);}
void w8(unsigned a,unsigned v){c->busWrite8(c,a,v);}void w16(unsigned a,unsigned v){c->busWrite16(c,a,v);}void w32(unsigned a,unsigned v){c->busWrite32(c,a,v);}
unsigned e_pc(){return ((struct ARMCore*)c->cpu)->gprs[15];}
int e_save(const char*p){struct VFile*f=VFileOpen(p,O_CREAT|O_TRUNC|O_RDWR);int r=mCoreSaveStateNamed(c,f,0);f->close(f);return r;}
int e_load(const char*p){struct VFile*f=VFileOpen(p,O_RDONLY);int r=mCoreLoadStateNamed(c,f,0);f->close(f);return r;}
// esegue una funzione della ROM quando la CPU sta nel ciclo principale in [lo,hi)
int e_call(unsigned fn,unsigned lo,unsigned hi,unsigned a,unsigned b,unsigned d,unsigned e){struct ARMCore*u=c->cpu;int i;
 for(i=0;i<3000000;i++){unsigned p=u->gprs[15]-4;if(u->executionMode==MODE_THUMB&&p>=lo&&p<hi)break;c->step(c);}if(i==3000000)return -1;
 int32_t s[16];memcpy(s,u->gprs,64);union PSR ps=u->cpsr;unsigned back=(u->gprs[15]-2);
 u->gprs[0]=a;u->gprs[1]=b;u->gprs[2]=d;u->gprs[3]=e;u->gprs[14]=0x02000001|0;w16(0x0203ff00,0xe7fe);u->gprs[14]=0x0203ff01;u->gprs[15]=fn&~1;ThumbWritePC(u);
 for(i=0;i<9000000;i++){if((unsigned)u->gprs[15]-2==0x0203ff00||(unsigned)u->gprs[15]-4==0x0203ff00){if(u->privilegeMode!=MODE_IRQ)break;}c->step(c);}
 int ret=u->gprs[0];memcpy(u->gprs,s,64);u->cpsr=ps;u->gprs[15]=back;ThumbWritePC(u);return i==9000000?-2:ret;}
int e_sav(const char*p){struct VFile*f=VFileOpen(p,O_CREAT|O_RDWR);if(!f)return 0;int r=c->loadSave(c,f);return r;}
void e_reset(void){c->reset(c);}
int e_savdump(const char*p){void*d=NULL;size_t n=c->savedataClone(c,&d);FILE*f=fopen(p,"wb");fwrite(d,1,n,f);fclose(f);free(d);return n;}
