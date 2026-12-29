// mGBA nel browser: nucleo minimo
#include <stdlib.h>
#include <string.h>
#include <emscripten.h>
#include <mgba/core/core.h>
#include <mgba/core/config.h>
#include <mgba/core/log.h>
#include <mgba/gba/core.h>
#include <mgba/core/blip_buf.h>
#include <mgba/core/serialize.h>
#include <mgba/internal/gba/gba.h>
#include <mgba/internal/arm/arm.h>
#include <mgba-util/vfs.h>
#define X EMSCRIPTEN_KEEPALIVE
static void nolog(struct mLogger*l,int c,enum mLogLevel v,const char*f,va_list a){}
static struct mLogger LG={.log=nolog};
static struct mCore*c;static color_t fb[240*160];static short snd[2*4096];
X void*w_alloc(int n){return malloc(n);}
X int w_open(void*rom,int n,void*sav,int sn,int rate){
 mLogSetDefaultLogger(&LG);c=GBACoreCreate();if(!c)return 1;c->init(c);mCoreInitConfig(c,NULL);
 c->setVideoBuffer(c,fb,240);c->setAudioBufferSize(c,2048);
 if(!c->loadROM(c,VFileFromMemory(rom,n)))return 2;
 c->loadSave(c,VFileMemChunk(sav,sn));{struct mCoreOptions o={.skipBios=true,.volume=0x100,.audioBuffers=2048};mCoreConfigLoadDefaults(&c->config,&o);}mCoreLoadConfig(c);c->opts.skipBios=true;c->reset(c);
 double f=c->frequency(c);blip_set_rates(c->getAudioChannel(c,0),f,rate);blip_set_rates(c->getAudioChannel(c,1),f,rate);return 0;}
X void w_sav(void*sav,int sn){c->loadSave(c,VFileMemChunk(sav,sn));c->reset(c);}
X void w_reset(void){c->reset(c);}
/* velocita': il suono viene compresso nello stesso tempo; i fotogrammi intermedi non si disegnano */
static int rt;X void w_rate(int rate,double vel){double f=c->frequency(c)*vel;rt=rate;blip_set_rates(c->getAudioChannel(c,0),f,rate);blip_set_rates(c->getAudioChannel(c,1),f,rate);}
X void w_salta(int k){((struct GBA*)c->board)->video.frameskipCounter=1;c->setKeys(c,k);c->runFrame(c);}
/* istantanee: solo lo stato della macchina, il salvataggio su cartuccia resta quello che e' */
X int w_stdim(void){return c->stateSize(c);}
X int w_stsalva(void*p){return c->saveState(c,p);}
X int w_stcarica(void*p){return c->loadState(c,p);}
X unsigned w_pc(void){return ((struct ARMCore*)c->cpu)->gprs[15];}
X void w_run(int k){c->setKeys(c,k);c->runFrame(c);}
X void*w_fb(void){for(int i=0;i<240*160;i++)fb[i]|=0xff000000;return fb;}
X void*w_snd(void){return snd;}
X int w_audio(void){struct blip_t*l=c->getAudioChannel(c,0),*r=c->getAudioChannel(c,1);int n=blip_samples_avail(l);if(n>4096)n=4096;blip_read_samples(l,snd,n,1);blip_read_samples(r,snd+1,n,1);return n;}
static void*sd;static unsigned lastc;
X int w_savesize(void){free(sd);sd=NULL;return c->savedataClone(c,&sd);}
X void*w_saveptr(void){return sd;}
X unsigned r8(unsigned a){return c->busRead8(c,a);}
X unsigned r16(unsigned a){return c->busRead16(c,a);}
X unsigned r32(unsigned a){return c->busRead32(c,a);}
X void w8(unsigned a,unsigned v){c->busWrite8(c,a,v);}
X void w16(unsigned a,unsigned v){c->busWrite16(c,a,v);}
X void*w_ewram(void){size_t n;return c->getMemoryBlock(c,2,&n);}
