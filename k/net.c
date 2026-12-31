/* Gioco in compagnia via Internet: canale dati, amici sulla mappa, accodamento, lotte.
   Lo script per mGBA (amici.lua) sposta i byte fra gli anelli out/in di giocatori diversi. */
typedef unsigned char u8;typedef unsigned short u16;typedef unsigned u32;typedef short s16;typedef signed char s8;typedef int s32;
#define V8(a) (*(volatile u8*)(a))
#define V16(a) (*(volatile u16*)(a))
#define V32(a) (*(volatile u32*)(a))
#include "net_sym.h"
#define RN 0x1000
enum{HELLO=1,POS,REQ,CANCEL,REP,START,BLK,CLOSE,STBY,FOLLOW,BYE,INV,INVR,BLK3,HALT};
struct E{u8 g,m,dir,kind;s16 x,y;u8 av,el;};                     /* kind 0 fermo 1 passo 2 corsa 3 bici 4 salto 5 comparsa */
struct P{struct E at,q[12];u8 n,on,lead,gen;u16 seen;u8 lp[28];u8 gav,cl,st,mq;}; /* un altro giocatore */
struct N{
 u32 magic;volatile u8 conn,id,ver,stato;volatile u16 ow,or,iw,ir;
 volatile u8 out[RN],in[RN];
 struct P p[4];
 u8 pend[260];u16 pendn;
 u8 nb,n,me,op,peer[4];                    /* lotta in corso: giocatori e mio posto */
 u8 closing,cdone,sby,sdone;u16 stall;
 u8 rq_from,rq_op,ask_to,ask_res;u16 ask_t;
 u8 lead,fn,fst,push;struct E fq[26];      /* accodamento: capogruppo e percorso */
 struct E home,last;u16 frame;u8 warped,ini;
 u16 ta,tb;u16 sp;u8 lv,armed;u32 pid;u8 inv,ok,talk,res;u16 lost;u8 party,pul;u8 no,nn;u16 pal[16];};
#define Z ((struct N*)0x203d000)
#define ME (Z->id&3)
/* velocita' scelta da chi ospita (la scrive la pagina): le attese contate in fotogrammi si allungano */
static int vel(void){int v=V8(0x203f740);return v>1&&v<5?v:1;}
/* 2 contro 1: chi e' solo fa anche la parte del quarto giocatore (indice 3) con la seconda meta' della squadra */
#define META ((u8*)0x203f580)
#define UI V8(0x203f6b0)      /* chi sta usando i menu: 0 nessuno, battler+1 */
#define UIT V8(0x203f6b1)
#define SOLO (Z->nb&&Z->op==7&&Z->me==2)
#define PREDA META              /* caccia: il Pokemon trovato nell'erba (100 byte), uguale per tutti */
#define CACCIA (Z->nb&&Z->op==3)
#define COPPIA (Z->nb&&Z->op==4)        /* due allenatori trovati lungo la strada, insieme a chi mi segue */
#define RES V16(gSpecialVar_Result)
#define SV4 V16(gSpecialVar_0x8004)
#define SULPOSTO (CACCIA||COPPIA)
#define TRN(id) ((u8*)TRAINERS+40*(id))
#define INLOTTA (V32(gBattleTypeFlags)&0x20)
void*memcpy(void*d,const void*s,unsigned n){u8*a=d;const u8*b=s;while(n--)*a++=*b++;return d;}
void*memset(void*d,int c,unsigned n){u8*a=d;while(n--)*a++=c;return d;}
static void cp(void*d,const void*s,int n){u8*a=d;const u8*b=s;while(n--)*a++=*b++;}
static void zr(void*d,int n){u8*a=d;while(n--)*a++=0;}
static u8*SB1(void){return *(u8**)0x3005d8c;}
static u8*SB2(void){return *(u8**)0x3005d90;}
static u8*OE(int i){return (u8*)gObjectEvents+0x24*i;}
static u8*PL(void){return OE(V8(gPlayerAvatar+5));}
static int field(void){return (V32(gMain+4)&~1)==CB2_Overworld_a;}
static int seglen(void){return (Z->ow-Z->or)&0xffff;}
/* messaggio: lunghezza totale (2 byte), mittente, tipo, dati */
static int put(int t,const void*d,int n){
 int i,w=Z->ow,l=n+4;const u8*s=d;u8 h[4];if(!Z->conn||RN-seglen()<l+8)return 0;
 h[0]=l;h[1]=l>>8;h[2]=ME;h[3]=t;
 for(i=0;i<4;i++)Z->out[(w+i)&(RN-1)]=h[i];
 for(i=0;i<n;i++)Z->out[(w+4+i)&(RN-1)]=s[i];
 Z->ow=w+l;return 1;}
/* libero = sulla mappa e senza dialoghi: solo cosi' si puo' partire tutti insieme per una lotta */
static int libero(void){return field()&&!Z->nb&&!Z->armed&&!ArePlayerFieldControlsLocked();}
static void hello(void){
 struct{u8 lp[28];u8 lead,on;}h;u8*s=SB2();zr(&h,30);
 *(u16*)h.lp=0x4003;cp(h.lp+4,s+0xa,4);cp(h.lp+8,s,8);h.lp[0x10]=0x81;h.lp[0x12]=0x81;h.lp[0x13]=s[8];*(u32*)(h.lp+0x14)=0x2211;h.lp[0x1a]=4;
 h.lead=Z->lead;h.on=1|(Z->res=libero())<<1;put(HELLO,&h,30);}
static void sendpos(struct E*e){put(POS,e,10);}
static int peerok(int i){return i<4&&i!=ME&&Z->p[i].on;}
static void enq(struct E*q,u8*n,int mx,const struct E*e){
 if(*n>=mx){int i;for(i=1;i<*n;i++)q[i-1]=q[i];--*n;q[0].kind=5;}
 q[(*n)++]=*e;}
static void deq(struct E*q,u8*n){int i;for(i=1;i<*n;i++)q[i-1]=q[i];--*n;}
/* ---------- lotta: il livello "cavo" */
static int insess(int f){int i;for(i=0;i<Z->n;i++)if(Z->peer[i]==f)return i;return -1;}
static void dummycb(void){}
static void busy(void){V32(gLinkCallback)=(Z->pendn||Z->closing||Z->sby)?(u32)dummycb:0;}
int h_SendBlock(u32 mask,const void*src,u16 size){
 if(!Z->nb)return o_SendBlock(mask,src,size);
 if(size>256)size=256;
 if(SOLO&&!INLOTTA){u32 o=(u32)src-gPlayerParty;const void*q=o<300?(const void*)(META+o):src;if(size==96){cp((void*)(gPlayerParty+300),META,300);SetMultiPartnerMenuParty(3);q=(const void*)gMultiPartnerParty;}put(BLK3,q,size);cp((void*)(gBlockRecvBuffer+0x300),q,size);V8(gBlockReceivedStatus+3)=1;}
 put(BLK,src,size);
 if(V8(gBlockReceivedStatus+Z->me)){cp(Z->pend,src,size);Z->pendn=size;busy();}
 else{cp((void*)(gBlockRecvBuffer+0x100*Z->me),src,size);V8(gBlockReceivedStatus+Z->me)=1;}
 return 1;}
int h_GetMultiplayerId(void){return Z->nb?Z->me:o_GetMultiplayerId();}
void h_SetCloseLinkCallback(void){if(!Z->nb){o_SetCloseLinkCallback();return;}if(!Z->closing&&V8(gReceivedRemoteLinkPlayers)){Z->closing=1;put(CLOSE,0,0);busy();}}
void h_SetLinkStandbyCallback(void){if(!Z->nb){o_SetLinkStandbyCallback();return;}if(!Z->sby){Z->sby=1;put(STBY,0,0);busy();}}
void h_OpenLink(void){if(!Z->nb){o_OpenLink();return;}V8(gReceivedRemoteLinkPlayers)=1;}
int h_GetLinkPlayerCount(void){return Z->nb&&Z->op==7&&INLOTTA?3:V32(gLinkStatus)>>2&7;}
/* chi e' solo comanda due Pokemon: i menu si aprono uno alla volta */
/* il secondo Pokemon usa il controllo "alleato" per le animazioni e quello "giocatore" per menu e messaggi di attesa */
static int cmdui(int c){return (c>=18&&c<=22)||c==50||c==CMD_STANDBY||c==CMD_STANDBY+1;}
static int turno(int b){
 int c=V8(gBattleBufferA+0x200*b),sc=c>=18&&c<=22;
 if(sc){if(UI&&UI!=b+1)return 0;if(!UI&&(V32(gMain+4)!=(BattleMainCB2_a|1)||(V8(gPaletteFade+7)&0x80)))return 0;UI=b+1;UIT=0;}
 else if(UI==b+1)UI=0;
 else if(UI&&c==CMD_STANDBY)return 0;
 return 1;}
/* un comando rimandato resta in FERMI: la conferma degli altri giocatori spegnerebbe il suo segnale */
#define FERMI V8(0x203f6b2)
static int smista(int g){                          /* 1 = gia' gestito */
 int b=V8(gActiveBattler),m=1<<b,era,c;
 if(!SOLO||!((b==1)||(b==3)))return 0;
 era=V32(gBattleControllerExecFlags)&m;
 if(!era&&!(FERMI&m))return 0;
 if(!turno(b)){FERMI|=m;return 1;}
 FERMI&=~m;c=V8(gBattleBufferA+0x200*b);
 V32(gBattleControllerExecFlags)|=m;
 if(b==1||cmdui(c))o_PlayerBufferRunCommand();else o_LinkPartnerBufferRunCommand();
 if(!era)V32(gBattleControllerExecFlags)&=~m;
 return 1;}
void h_PlayerBufferRunCommand(void){if(!smista(0))o_PlayerBufferRunCommand();}
void h_LinkPartnerBufferRunCommand(void){if(!smista(1))o_LinkPartnerBufferRunCommand();}
static void ui_tick(void){if(UI){if(V32(gBattleControllerExecFlags)>>(UI+7)&1)UIT=0;else if(++UIT>45*vel())UI=0;}}
int h_DoesLinkPlayerCountMatchSaved(void){return Z->nb?1:o_DoesLinkPlayerCountMatchSaved();}
/* squadre dei nemici: livello scelto da noi; nella caccia i due avversari sono Pokemon selvatici */
void h_TrySetLinkBattleTowerEnemyPartyLevel(void){if(!Z->nb)o_TrySetLinkBattleTowerEnemyPartyLevel();}
void h_BtlController_EmitDrawTrainerPic(u8 b){if(Z->nb&&Z->op==3&&(V8(gActiveBattler)&1))return;o_BtlController_EmitDrawTrainerPic(b);}
static void nome_coppia(u8*d,u16 id){              /* nella schermata VS i nomi doppi ("GINA & MIA") si dividono */
 u32 k=(u32)d-gLinkPlayers;u8*n=TRN(id)+4;int i,m=11;
 if(k<140){m=7;if(Z->ta==Z->tb)for(i=0;i<10;i++)if(n[i]==0x2d&&i){if(k<84)m=i-(n[i-1]==0);else n+=i+1+(n[i+1]==0);break;}}
 if(m>7&&k<140)m=7;cp(d,n,m);d[m]=255;}
void h_GetFrontierTrainerName(u8*d,u16 id){if(Z->nb&&Z->op==3)GetSpeciesName(d,Z->sp);else if(COPPIA)nome_coppia(d,id);else o_GetFrontierTrainerName(d,id);}
int h_GetFrontierTrainerFrontSpriteId(u16 id){return COPPIA?TRN(id)[3]:o_GetFrontierTrainerFrontSpriteId(id);}
int h_GetFrontierOpponentClass(u16 id){return COPPIA?TRN(id)[1]:o_GetFrontierOpponentClass(id);}
/* caccia: niente presentazione delle squadre, scritta VS veloce e, dopo la vittoria, niente allenatori che parlano */
/* il menu dei Pokemon riconosce le squadre solo contro allenatori: nella caccia lo diciamo noi, altrimenti ai cambi l'ordine si rovina */
int h_IsMultiBattle(void){u32 f=V32(gBattleTypeFlags);return (f&0x41)==0x41&&(f&8||CACCIA)&&(V8(gMain+0x439)&2)!=0;}
void h_CB2_PreInitMultiBattle(void){if(SULPOSTO)SetMainCallback2(CB2_InitBattleInternal_a|1);else o_CB2_PreInitMultiBattle();}
void h_InitLinkBattleVsScreen(u8 t){int i;for(i=0;i<(SULPOSTO?6:1)&&V8(gTasks+40*t+4);i++)o_InitLinkBattleVsScreen(t);}
void h_HandleEndTurn_BattleWon(void){o_HandleEndTurn_BattleWon();if(SULPOSTO)V32(gBattlescriptCurrInstr)=FINE_LOTTA;}
void h_HandleEndTurn_BattleLost(void){o_HandleEndTurn_BattleLost();if(COPPIA)V32(gBattlescriptCurrInstr)=FINE_LOTTA;}
/* Teletrasporto, Boato e Turbine chiudono la lotta senza dirlo agli altri giocatori: prima di uscire si manda anche a loro la fine */
#define DETTO V8(0x203f6b3)
void h_HandleEndTurn_FinishBattle(void){
 int a=V8(gCurrentActionFuncId),o=V8(gBattleOutcome)&0x7f;
 if(Z->nb&&!DETTO&&o>3&&(a==AZ_PROVA||a==AZ_FINITA)){DETTO=1;V8(gCurrentActionFuncId)=0;V32(gBattlescriptCurrInstr)=FINE_LOTTA;}
 o_HandleEndTurn_FinishBattle();}
/* sfondo del luogo in cui ci si trova, non quello delle lotte via cavo */
void h_DrawMainBattleBackground(void){u32 f=V32(gBattleTypeFlags);if(SULPOSTO)V32(gBattleTypeFlags)=f&~0x102;o_DrawMainBattleBackground();V32(gBattleTypeFlags)=f;}
int h_LoadChosenBattleElement(u8 k){int r;u32 f=V32(gBattleTypeFlags);if(SULPOSTO)V32(gBattleTypeFlags)=f&~0x102;r=o_LoadChosenBattleElement(k);V32(gBattleTypeFlags)=f;return r;}
static void reset_link(void){int i;Z->closing=Z->sby=0;Z->cdone=Z->sdone=0;Z->pendn=0;Z->stall=0;for(i=0;i<4;i++){Z->p[i].cl=Z->p[i].st=0;V8(gBlockReceivedStatus+i)=0;}UI=0;V32(gLinkCallback)=0;}
static void stop_nb(void){Z->nb=0;Z->armed=0;reset_link();V8(gReceivedRemoteLinkPlayers)=0;V32(gLinkStatus)=0;}
/* l'amico si e' scollegato a meta' lotta: si torna alla mappa */
static void abort_nb(void){
 u32 c=V32(gMain+4)&~1;
 {u8 b[4];cp(b,&Z->pid,4);put(HALT,b,4);}         /* chi era in pausa (telefono bloccato) lo scopre quando riprende */
 if(COPPIA&&!Z->me){stop_nb();if(Z->party){Z->party=0;LoadPlayerParty();}V32(gBattleTypeFlags)=0;ScriptContext_SetupScript(S_INTER);}   /* era partita dal dialogo dell'allenatore, che ci sfidera' di nuovo */
 stop_nb();Z->lost=1;
 if(c!=CB2_Overworld_a){
  V32(gMain+0xc)=0;V8(gMain+0x439)&=~2;if(V32(gPreBattleCallback1))V32(gMain)=V32(gPreBattleCallback1);
  V32(gMain+8)=CB2_ReturnToFieldContinueScriptPlayMapMusic_a|1;
  m4aSongNumStop(SE_LOW);ResetTasks();ResetSpriteData();
  if(V32(gBattleStruct)){FreeAllWindowBuffers();FreeBattleResources();FreeBattleSpritesData();FreeMonSpritesGfx();}
  V8(gBattleOutcome)=4;V16(gSpecialVar_Result)=4;SetMainCallback2(CB2_ReturnToFieldContinueScriptPlayMapMusic_a|1);}}
/* un compagno ha annullato questa lotta? si guarda in tutta la coda: i dati della lotta davanti potrebbero aspettare per sempre */
static int annullata(void){
 int r=Z->ir,k,av;
 for(k=0;k<400&&(av=(Z->iw-r)&0xffff)>=4;k++){
  int l=Z->in[r&(RN-1)]|Z->in[(r+1)&(RN-1)]<<8,i;u32 v=0;if(l<4||l>264||av<l)break;
  if(Z->in[(r+3)&(RN-1)]==HALT&&l==8&&insess(Z->in[(r+2)&(RN-1)]&3)>=0){for(i=0;i<4;i++)v|=(u32)Z->in[(r+4+i)&(RN-1)]<<(8*i);if(v==*(u32*)&Z->pid)return 1;}
  r+=l;}
 return 0;}
/* Chi non comanda la lotta esegue un ordine solo finche' e' acceso il bit del primo giocatore, che si spegne appena quello conferma.
   Se la conferma arriva in anticipo (pacchetti in gruppo) l'ordine resterebbe a meta' per sempre: lo si tiene acceso fino alla nostra. */
#define RIPRESI V8(0x203f6b4)
static void riprendi(void){
 int b;u32 f=V32(gBattleControllerExecFlags);
 if(!Z->me||!INLOTTA){RIPRESI=0;return;}
 for(b=0;b<4;b++){
  int mio=f>>(4*Z->me+b)&1,m=1<<b;u32 c=V32(gBattlerControllerFuncs+4*b)&~1;
  if(RIPRESI&m){if(!mio){f&=~m;RIPRESI&=~m;}}
  else if(mio&&!(f&m)&&V8(gBattleBufferA+0x200*b)<56&&(c==PlayerBufferRunCommand_a||c==LinkOpponentBufferRunCommand_a||c==LinkPartnerBufferRunCommand_a)){if(SOLO&&(b&1))FERMI|=m;else{f|=m;RIPRESI|=m;}}}   /* chi e' solo ha gia' il suo rinvio: vedi smista */
 V32(gBattleControllerExecFlags)=f;}
static void link_tick(void){
 int i,ok;
 for(i=0;i<Z->n;i++)if(i!=Z->me&&!Z->p[Z->peer[i]].on){abort_nb();return;}
 riprendi();
 V32(gLinkStatus)=0x40|(Z->op==7?4:Z->n)<<2|(Z->me==0)<<5;
 if(Z->op==3)V32(gBattleTypeFlags)&=~8;
 if(SOLO)ui_tick();
 V8(gMain+0x439)&=~4;                       /* niente richiesta di registrare la lotta */
 if(Z->pendn&&!V8(gBlockReceivedStatus+Z->me)){cp((void*)(gBlockRecvBuffer+0x100*Z->me),Z->pend,Z->pendn);V8(gBlockReceivedStatus+Z->me)=1;Z->pendn=0;}
 if(Z->closing){for(ok=1,i=0;i<Z->n;i++)if(i!=Z->me&&(s8)(Z->p[Z->peer[i]].cl-Z->cdone)<=0)ok=0;if(ok){Z->cdone++;Z->closing=0;V8(gReceivedRemoteLinkPlayers)=0;}}
 if(Z->sby){for(ok=1,i=0;i<Z->n;i++)if(i!=Z->me&&(s8)(Z->p[Z->peer[i]].st-Z->sdone)<=0)ok=0;if(ok){Z->sdone++;Z->sby=0;}}
 busy();}
/* ---------- ricezione */
static void gone(int f){struct P*p=Z->p+f;p->on=0;p->n=0;if(Z->lead==f)Z->lead=255;if(Z->ask_to==f&&!Z->ask_res)Z->ask_res=2;if(Z->rq_from==f)Z->rq_from=255;}
static void recv(void){
 int k;static const u8 mn[]={0};(void)mn;
 for(k=0;k<24;k++){
  int av=(Z->iw-Z->ir)&0xffff,l,i,f,t;u8 b[264];int r=Z->ir;struct P*p;
  if(av<4)return;
  l=Z->in[r&(RN-1)]|Z->in[(r+1)&(RN-1)]<<8;
  if(l<4||l>264){Z->ir=Z->iw;return;}
  if(av<l)return;
  f=Z->in[(r+2)&(RN-1)]&3;t=Z->in[(r+3)&(RN-1)];p=Z->p+f;
  if((t==BLK||t==BLK3)&&(Z->nb||Z->armed)){
   i=t==BLK3?3:insess(f);
   if(i>=0){
    if(!Z->nb||!V8(gReceivedRemoteLinkPlayers)||(s8)(p->cl-Z->cdone)>0)return;     /* aspetta: non e' ancora il momento */
    if(V8(gBlockReceivedStatus+i)){if(!Z->closing||++Z->stall<40)return;}
    Z->stall=0;
    {volatile u8*d=(u8*)(gBlockRecvBuffer+0x100*i);int j;for(j=0;j<l-4;j++)d[j]=Z->in[(r+4+j)&(RN-1)];}
    V8(gBlockReceivedStatus+i)=1;Z->ir=r+l;p->seen=0;continue;}}
  for(i=4;i<l;i++)b[i-4]=Z->in[(r+i)&(RN-1)];
  Z->ir=r+l;p->seen=0;
  if(f==ME)continue;
  if(t==HELLO){int nw=!p->on;cp(p->lp,b,28);p->lead=b[28];p->gen=b[29]>>1&1;p->on=1;if(nw){p->n=0;hello();if(Z->last.x>-100)sendpos(&Z->last);}}
  else if(t==BYE)gone(f);
  else if(!p->on)continue;
  else if(t==POS){struct E e;int qui;cp(&e,b,10);qui=e.kind==5&&e.g==p->at.g&&e.m==p->at.m&&e.x==p->at.x&&e.y==p->at.y;   /* ricomparso dov'era (dopo una lotta): la fila non si muove */
   if(e.kind==0&&p->n==0){p->at=e;enq(p->q,&p->n,12,&e);}else enq(p->q,&p->n,12,&e);p->at=e;if(Z->lead==f&&e.kind&&!qui)enq(Z->fq,&Z->fn,24,&e);}
  else if(t==REQ&&b[0]==ME){Z->rq_from=f;Z->rq_op=b[1];}
  else if(t==CANCEL&&b[0]==ME){if(Z->rq_from==f)Z->rq_from=255;else if(!Z->nb)Z->ask_t=9000;}
  else if(t==REP&&b[0]==ME&&Z->ask_to==f)Z->ask_res=b[1]?1:2;
  else if(t==FOLLOW)p->lead=b[0];
  else if(t==START){for(i=0;i<b[1]&&i<4;i++)if(b[2+i]==ME)break;if(i<b[1]&&!Z->nb){Z->op=b[0];Z->n=b[1];cp(Z->peer,b+2,4);Z->me=i;cp(&Z->ta,b+6,2);cp(&Z->tb,b+8,2);cp(&Z->sp,b+10,2);Z->lv=b[12];cp(&Z->pid,b+14,4);if(Z->op==3)cp(PREDA,b+18,100);reset_link();Z->armed=1;}}
  else if(t==INV&&b[0]==ME){Z->rq_from=f;Z->rq_op=b[1]==7?9:8;}
  else if(t==INVR&&b[0]==ME){if(b[1])Z->ok|=1<<f;else{Z->ok|=0x80;Z->no++;}}
  else if(t==CLOSE)p->cl++;
  else if(t==STBY)p->st++;
 }}
int h_HandleLinkConnection(void){
 int i;
 if(Z->magic!=0x324b4e4c){zr((void*)Z,sizeof(struct N));Z->magic=0x324b4e4c;Z->ver=1;Z->lead=Z->rq_from=Z->ask_to=255;Z->last.x=-999;
  /* testi $1 $2 $3 mai preparati: senza un fine testo una scritta puo' sfondare la memoria e bloccare tutto */
  for(i=0;i<3;i++)if(!V8(0x2021cc4+256*i)&&!V8(0x2021cc4+256*i+255))V8(0x2021cc4+256*i)=255;}
 if(!SB1()||!field()&&!Z->ini)goto fine;
 if(Z->conn){
  if(field())Z->ini=1;
  if(Z->stato==0){Z->stato=1;hello();}
  if(Z->nb&&annullata())abort_nb();
  recv();
  if(Z->ini&&((++Z->frame&127)==0||Z->res!=libero()))hello();
  for(i=0;i<4;i++)if(Z->p[i].on&&!((Z->iw-Z->ir)&0xffff)&&++Z->p[i].seen>1200*vel())gone(i);
 }else if(Z->stato){for(i=0;i<4;i++)gone(i);Z->stato=0;Z->ow=Z->or=0;Z->ir=Z->iw;}
 if(!field())Z->warped=1;
 fine:
 if(Z->nb){link_tick();return 0;}
 return o_HandleLinkConnection();}
/* ---------- amici sulla mappa */
#define LID 0xe0
static int ghost(int i){int k;for(k=0;k<16;k++){u8*o=OE(k);if((o[0]&1)&&o[8]==LID+i)return k;}return -1;}
static int form(int av){return av&8?3:av&2?1:av&4?2:0;}
static int gfx(struct P*p,int av){static const u8 io[2][4]={{0,1,63,2},{89,90,91,92}};int g=p->lp[0x13]&1;return g==(SB2()[8]&1)?io[g][form(av)]:(g?105:100)+form(av);}
static int act(int kind,int d){return kind==2?GetPlayerRunMovementAction(d):kind==3?GetRideWaterCurrentMovementAction(d):kind==4?GetJump2MovementAction(d):kind==1?GetWalkNormalMovementAction(d):GetFaceDirectionMovementAction(d);}
/* l'amico dell'altro sesso usa una tavolozza tutta sua (la 11), senza toccare quella degli oggetti speciali */
#define PU ((u16*)gPlttBufferUnfaded+256)
#define PF ((u16*)gPlttBufferFaded+256)
static void pal_prima(u16*b){cp(b,PU+160,32);cp(b+16,PF+160,32);b[32]=V16(sCurrentSpecialObjectPaletteTag);}
static void pal_dopo(u16*b,struct P*p,u8*o){
 int g=p->lp[0x13]&1;u8*s;
 if(g==(SB2()[8]&1))return;
 if(b){cp(PU+160,b,32);cp(PF+160,b+16,32);V16(sCurrentSpecialObjectPaletteTag)=b[32];}
 {int i,d=0;for(i=1;i<16;i++)if(PU[176+i]!=Z->pal[i])d=1;
  if(d||b){PatchObjectPalette(g?0x1110:0x1100,11);cp(Z->pal,PU+176,32);UpdateSpritePaletteWithWeather(11);}}
 s=(u8*)gSprites+0x44*o[4];s[5]=(s[5]&15)|0xb0;}
static void ghosts(void){
 u16 sb[34];
 u8*s=SB1();int i,g=s[4],m=s[5],px=*(s16*)s,py=*(s16*)(s+2);
 for(i=0;i<4;i++){
  struct P*p=Z->p+i;int k=ghost(i);struct E*t=p->n?p->q:&p->at;
  if(!peerok(i)||t->g!=g||t->m!=m){
   if(k>=0)RemoveObjectEvent(OE(k));
   while(p->n>1)deq(p->q,&p->n);
   if(p->n&&(p->q[0].g!=g||p->q[0].m!=m))p->n=0;
   continue;}
  {int dx=t->x-px,dy=t->y-py;if(dx<-8||dx>8||dy<-6||dy>7){if(k>=0)RemoveObjectEvent(OE(k));while(p->n>1)deq(p->q,&p->n);p->n=0;continue;}}
  if(k<0){
   pal_prima(sb);k=SpawnSpecialObjectEventParameterized(gfx(p,t->av),0,LID+i,t->x+7,t->y+7,t->el);if(k>=16)continue;pal_dopo(sb,p,OE(k));
   p->gav=t->av;ObjectEventTurn(OE(k),t->dir);if(p->n)deq(p->q,&p->n);continue;}
  {u8*o=OE(k);pal_dopo(0,p,o);
   if(o[1]&1)continue;                                                         /* bloccato da un dialogo */
   if((o[0]&0x40)&&!ObjectEventClearHeldMovementIfFinished(o))continue;
   if(p->n){
    struct E e=p->q[0];int dx=e.x+7-*(s16*)(o+0x10),dy=e.y+7-*(s16*)(o+0x12),ad=(dx<0?-dx:dx)+(dy<0?-dy:dy);
    deq(p->q,&p->n);
    if(form(e.av)!=form(p->gav)){pal_prima(sb);ObjectEventSetGraphicsId(o,gfx(p,e.av));pal_dopo(sb,p,o);p->gav=e.av;}
    if(e.kind==5||ad>2||(ad==2&&dx&&dy)){MoveObjectEventToMapCoords(o,e.x+7,e.y+7);ObjectEventTurn(o,e.dir);}
    else if(ad==0)ObjectEventSetHeldMovement(o,act(0,e.dir));
    else{int d=dx>0?4:dx<0?3:dy>0?1:2,kd=ad==2?4:e.kind==0?1:e.kind;if(p->n>3&&kd<3)kd=3;ObjectEventSetHeldMovement(o,act(kd,d));}
   }}}}
int h_GetObjectEventScriptPointerByLocalIdAndMap(u8 l,u8 m,u8 g){if(l>=LID&&l<LID+4&&Z->magic==0x324b4e4c){Z->talk=l-LID;return S_AMICO;}return o_GetObjectEventScriptPointerByLocalIdAndMap(l,m,g);}
/* gli amici bloccano il passo, ma non chi li accompagna e non chi insiste */
int h_DoesObjectCollideWithObjectAt(u8*o,s16 x,s16 y){
 int i,r,hit=-1;u8 sv[4];
 for(i=0;i<4;i++){int k=ghost(i);sv[i]=255;if(k>=0){u8*q=OE(k);if(*(s16*)(q+0x10)==x&&*(s16*)(q+0x12)==y&&o==PL())hit=i;if(o!=PL()||Z->p[i].lead==ME||Z->lead==i||Z->push>20){sv[i]=k;q[0]&=~1;}}}
 if(o==PL()){if(hit>=0){if(Z->push<40)Z->push++;}else if(Z->push)Z->push--;}
 r=o_DoesObjectCollideWithObjectAt(o,x,y);
 for(i=0;i<4;i++)if(sv[i]!=255)OE(sv[i])[0]|=1;
 return r;}
/* ---------- la mia posizione */
#define VICINO Z->fst           /* 0 = dopo un cambio di mappa non mio (per esempio al Centro): raggiungi il capogruppo */
static void me(void){
 u8*o=PL(),*s=SB1();struct E e;int f=V8(gPlayerAvatar);
 e.g=s[4];e.m=s[5];e.x=*(s16*)(o+0x10)-7;e.y=*(s16*)(o+0x12)-7;e.dir=o[0x18]&15;e.av=f;e.el=o[0xb]&15;
 if(e.x==Z->last.x&&e.y==Z->last.y&&e.g==Z->last.g&&e.m==Z->last.m){if(e.dir==Z->last.dir&&e.av==Z->last.av&&!Z->warped)return;e.kind=Z->warped?5:0;}
 else if(Z->warped)e.kind=5;
 else{int dx=e.x-Z->last.x,dy=e.y-Z->last.y;e.dir=o[0x18]>>4;
  if(e.g==Z->last.g&&e.m==Z->last.m&&(dx*dx+dy*dy)==4)e.kind=4;
  else if(f&6)e.kind=3;else e.kind=(f&0x80)?2:1;if(f&8)e.kind=3;}
 if(e.g!=Z->last.g||e.m!=Z->last.m){if(e.kind==5)VICINO=0;}
 Z->warped=0;Z->last=e;sendpos(&e);}
/* ---------- accodamento: il mio personaggio ripete i passi del capogruppo */
/* il comando di teletrasporto tiene le coordinate in un byte con segno: oltre 127 (Percorsi 111, 119, 121, 23, 17...) si finiva al centro della mappa */
void n_lungo(void){u8*w=Z->pend;if(w[0]==0x69)w+=8;else w--;V16(0x20322e8)=w[5]|w[6]<<8;V16(0x20322ea)=w[7]|w[8]<<8;}
static void lungo(volatile u8*w,int i){u32 f=(u32)n_lungo|1;w[i]=0x23;w[i+1]=f;w[i+2]=f>>8;w[i+3]=f>>16;w[i+4]=f>>24;w[i+5]=0x27;w[i+6]=0x6b;w[i+7]=2;}
static void vai(struct E*e){volatile u8*w=(u8*)Z->pend;{u8*s=SB1();w[0]=0x69;w[1]=0x3f;w[2]=s[4];w[3]=s[5];w[4]=255;w[5]=s[0];w[6]=s[1];w[7]=s[2];w[8]=s[3];w+=8;}   /* 0x3f: da dove vengo, per le uscite "dinamiche" (ascensori) */
 w[1]=0x39;w[2]=e->g;w[3]=e->m;w[4]=255;w[5]=e->x;w[6]=e->x>>8;w[7]=e->y;w[8]=e->y>>8;lungo(w,9);ScriptContext_SetupScript((u32)Z->pend);LockPlayerFieldControls();}
/* posto nella fila: 1 subito dietro al capogruppo, poi 2 e 3 */
static int posto(void){int i,n=1;for(i=0;i<ME;i++)if(peerok(i)&&Z->p[i].lead==Z->lead)n++;return n;}
static void segui(void){
 u8*o=PL();struct E e;int g=SB1()[4],m=SB1()[5];
 if(ObjectEventIsMovementOverridden(o)&&!ObjectEventClearHeldMovementIfFinished(o))return;
 if(V16(gMain+0x2e)&2){ScriptContext_SetupScript(S_STACCA);LockPlayerFieldControls();return;}
 if(!Z->fn)return;
 e=Z->fq[0];
 if(e.kind==5){                                   /* il capogruppo ha cambiato mappa */
  deq(Z->fq,&Z->fn);VICINO=1;
  if(e.g==g&&e.m==m&&e.x+7==*(s16*)(o+0x10)&&e.y+7==*(s16*)(o+0x12))return;
  vai(&e);return;}
 {int i,r=posto(),cm=0;for(i=0;i<Z->fn;i++)if(Z->fq[i].kind==5)cm=1;
  if(Z->fn<=r&&!cm)return;                        /* resta indietro di tanti passi quanto il suo posto */
  if(e.g==g&&e.m==m)VICINO=1;else if(!VICINO){VICINO=1;deq(Z->fq,&Z->fn);vai(&e);return;}}
 deq(Z->fq,&Z->fn);
 if(e.kind==0)return;
 {int dx=e.x+7-*(s16*)(o+0x10),dy=e.y+7-*(s16*)(o+0x12),ad=(dx<0?-dx:dx)+(dy<0?-dy:dy),d=e.dir,k=e.kind;
  int fl=e.av&15,mf=V8(gPlayerAvatar)&15;
  if((fl&14)!=(mf&14))SetPlayerAvatarTransitionFlags(fl&8?8:fl&2?2:fl&4?4:1);
  if(e.g==g&&e.m==m){
   if(ad==0)return;
   if(ad==2&&dx&&dy){int i;for(i=Z->fn;i>0;i--)Z->fq[i]=Z->fq[i-1];Z->fn++;Z->fq[0]=e;dy=0;ad=1;k=1;}   /* in diagonale: due passi */
   else if(ad>2){vai(&e);return;}
   d=dx>0?4:dx<0?3:dy>0?1:2;if(ad==2)k=4;else if(k==4)k=1;}
  if(Z->fn>2+posto()&&k<3)k=3;
  ObjectEventSetHeldMovement(o,act(k,d));}}
void h_DoCB1_Overworld(u16 nk,u16 hk){
 if(Z->magic==0x324b4e4c&&!Z->pul){int i;Z->pul=1;for(i=0;i<4;i++){int k=ghost(i);if(k>=0)RemoveObjectEvent(OE(k));}}  /* amici rimasti nel salvataggio */
 if(Z->magic==0x324b4e4c&&Z->conn&&Z->ini){
  me();
  if(!ArePlayerFieldControlsLocked()){
   ghosts();
   if(Z->rq_from<4&&!Z->armed&&Z->rq_from!=ME&&(Z->lead>3||Z->rq_from==Z->lead)&&!(V8(gPlayerAvatar+3)==1)){
    ScriptContext_SetupScript(S_RICH);LockPlayerFieldControls();return;}
   if(Z->armed&&Z->rq_from>3&&Z->ask_to>3){
    if(Z->lead<4){UpdatePlayerAvatarTransitionState();DoPlayerAvatarTransition();if(ObjectEventIsMovementOverridden(PL())&&!ObjectEventClearHeldMovementIfFinished(PL()))return;}
ScriptContext_SetupScript(S_VIA);LockPlayerFieldControls();return;}
   if(Z->lead<4){UpdatePlayerAvatarTransitionState();DoPlayerAvatarTransition();segui();return;}
  }
 }else if(Z->magic==0x324b4e4c&&Z->ini){int i;for(i=0;i<4;i++){int k=ghost(i);if(k>=0)RemoveObjectEvent(OE(k));}Z->ini=Z->conn;}
 o_DoCB1_Overworld(nk,hk);}
/* ---------- funzioni chiamate dagli script */
static void nome(int i){cp((void*)gStringVar1,Z->p[i&3].lp+8,8);V8(gStringVar1+7)=255;}
static int maxlv(void){int i,b=5;for(i=0;i<V8(gPlayerPartyCount);i++){int l=GetMonData((void*)(gPlayerParty+100*i),56,0);if(l>b)b=l;}return b;}
void n_nome(void){nome(Z->talk);RES=Z->p[Z->talk&3].lead==ME?1:0;}
void n_nomer(void){nome(Z->rq_from);RES=Z->rq_op;}
static int vivi(void){int i,n=0;for(i=0;i<V8(gPlayerPartyCount);i++){u8*q=(u8*)(gPlayerParty+100*i);if(GetMonData(q,65,0)&&GetMonData(q,65,0)!=412)n++;}return n;}
void n_vivi(void){RES=vivi();}
/* Regigigas: 1 = i tre Regi sono in squadra (le uova non contano), 0 = no, 2 = no, ma uno sconfitto e mai catturato e' tornato */
void n_regi(void){int i,k,m=0,t=0;
 for(i=0;i<V8(gPlayerPartyCount);i++){k=GetMonData((u8*)(gPlayerParty+100*i),65,0)-401;if(k>=0&&k<3)m|=1<<k;}
 if(m!=7)for(k=0;k<3;k++){u32 f=0x1bb+k;volatile u8*q=(volatile u8*)(V32(0x3005d8c)+0x1270+(f>>3));
  if(!GetSetPokedexFlag(SpeciesToNationalPokedexNum(401+k),1)&&(*q>>(f&7)&1)){*q&=~(1<<(f&7));t=1;}}
 RES=m==7?1:t?2:0;}
void n_chiedi(void){                              /* SV4 = proposta */
 u8 b[2];RES=0;
 if(SV4==3){int i;b[1]=3;for(i=0;i<4;i++)if(peerok(i)&&Z->p[i].lead!=ME){b[0]=i;put(REQ,b,2);}RES=7;return;}   /* caccia: invito a tutti, chi accetta si accoda */
 if(SV4==1&&vivi()<2){RES=6;return;}
 if(SV4==7){int i,n=0;for(i=0;i<4;i++)n+=peerok(i);if(n<2){RES=5;return;}}
 if(SV4==6){int i,n=0;for(i=0;i<4;i++)n+=peerok(i);if(n<3){RES=4;return;}}
 b[0]=Z->talk;b[1]=SV4;Z->ask_to=Z->talk;Z->ask_res=0;Z->ask_t=0;put(REQ,b,2);}
void n_attesa(void){                              /* 0 aspetta, 1 si, 2 no */
 if(Z->ask_res)RES=Z->ask_res;else if(++Z->ask_t>1500*vel()||(V16(gMain+0x2c)&2)){u8 b=Z->ask_to;put(CANCEL,&b,1);RES=2;}else RES=0;
 if(RES)Z->ask_to=255;}
void n_rispondi(void){u8 b[2];b[0]=Z->rq_from;int no=RES==1&&(Z->rq_op==1||Z->rq_op==9)&&vivi()<2;b[1]=RES==1&&!no;RES=0;if(b[0]>3){RES=2;return;}
 if(Z->rq_op>=8)put(INVR,b,2);else put(REP,b,2);
 RES=no?3:b[1]?1:2;Z->talk=b[0];SV4=Z->rq_op;Z->rq_from=255;}
static void lega(int l){Z->lead=l;Z->fn=0;Z->home=Z->last;{u8 b=l;put(FOLLOW,&b,1);}if(l<4){struct E e=Z->p[l].at;e.kind=(e.g==Z->last.g&&e.m==Z->last.m)?1:5;Z->fq[0]=e;Z->fn=1;}}
void n_segui(void){lega(Z->talk);}
void n_stacca(void){u8 b=255;Z->lead=255;Z->fn=0;put(FOLLOW,&b,1);RES=(Z->home.g==Z->last.g&&Z->home.m==Z->last.m)?0:1;}
void n_casa(void){volatile u8*w=(u8*)Z->pend;w[0]=0x39;w[1]=Z->home.g;w[2]=Z->home.m;w[3]=255;w[4]=Z->home.x;w[5]=Z->home.x>>8;w[6]=Z->home.y;w[7]=Z->home.y>>8;lungo(w,8);ScriptContext_SetupScript((u32)Z->pend);}
/* 2 contro 2: il capogruppo invita gli altri due */
void n_invita(void){int i;Z->ok=0;Z->no=0;for(i=0;i<4;i++)if(peerok(i)&&i!=Z->talk){u8 b[2];b[0]=i;b[1]=SV4;put(INV,b,2);}Z->ask_t=0;RES=0;}
void n_inviti(void){int i,n=0;for(i=0;i<4;i++)n+=Z->ok>>i&1;{int m=0;for(i=0;i<4;i++)m+=peerok(i);if(SV4==7&&Z->talk<4&&(Z->ok&0x80)&&Z->no<m-1)Z->ok&=~0x80;}
 RES=Z->ok&0x80?2:n>=(SV4==7?1:2)?1:++Z->ask_t>1500*vel()?2:0;if(RES==2)for(i=0;i<4;i++)if(peerok(i)){u8 b=i;put(CANCEL,&b,1);}}
void n_prepara(void){                             /* chi propone decide i dettagli e li manda */
 u8 b[18];int i,k;Z->op=SV4;Z->n=2;Z->me=0;Z->peer[0]=ME;Z->peer[1]=Z->talk;
 if(Z->op==6){Z->n=4;k=2;for(i=0;i<4;i++)if(i!=ME&&i!=Z->talk)Z->peer[k++]=i;}
 if(Z->op==7){Z->n=3;for(i=0;i<4;i++)if(Z->ok>>i&1){Z->peer[2]=i;break;}for(i=0;i<4;i++)if(peerok(i)&&i!=Z->talk&&i!=Z->peer[2]){u8 c=i;put(CANCEL,&c,1);}}
 Z->ta=Random()%300;Z->tb=(Z->ta+1+Random()%298)%300;Z->sp=0;Z->lv=maxlv();Z->pid=Random()|Random()<<16;
 zr(b,18);b[0]=Z->op;b[1]=Z->n;cp(b+2,Z->peer,4);cp(b+6,&Z->ta,2);cp(b+8,&Z->tb,2);cp(b+10,&Z->sp,2);b[12]=Z->lv;cp(b+14,&Z->pid,4);
 reset_link();Z->armed=1;put(START,b,18);}
/* incontro nell'erba del capogruppo: chi lo segue lotta con lui, a coppie; chi resta spaiato affronta lo stesso Pokemon da solo */
static int caccia(void){
 u8 b[118],g[4];int i,n=1,k;struct E*l=&Z->last;
 if(Z->magic!=0x324b4e4c||!Z->conn||!Z->ini||Z->nb||Z->armed||Z->lead<4||Z->rq_from<4||ArePlayerFieldControlsLocked()||GetCurrentMapWildMonHeaderId()==0xffff)return 0;
 g[0]=ME;for(i=0;i<4;i++)if(peerok(i)&&Z->p[i].lead==ME&&Z->p[i].gen&&Z->p[i].at.g==l->g&&Z->p[i].at.m==l->m)g[n++]=i;
 if(n<2)return 0;
 cp(PREDA,(void*)gEnemyParty,100);Z->sp=GetMonData((void*)gEnemyParty,11,0);Z->lv=GetMonData((void*)gEnemyParty,56,0);
 Z->op=3;Z->ta=Random()%300;Z->tb=(Z->ta+1+Random()%298)%300;Z->pid=Random();
 for(k=n-1&~1;k>=0;k-=2){                         /* per ultimo il mio gruppo */
  Z->n=n-k<2?1:2;zr(b,18);b[0]=3;b[1]=Z->n;Z->peer[0]=g[k];Z->peer[1]=Z->n>1?g[k+1]:0;cp(b+2,Z->peer,4);cp(b+6,&Z->ta,2);cp(b+8,&Z->tb,2);cp(b+10,&Z->sp,2);b[12]=Z->lv;cp(b+14,&Z->pid,4);cp(b+18,PREDA,100);
  put(START,b,118);}
 Z->me=0;reset_link();Z->armed=1;ScriptContext_SetupScript(S_VIA);LockPlayerFieldControls();return 1;}
void h_BattleSetup_StartWildBattle(void){if(caccia())return;if(FlagGet(0x88c))DoSafariBattle();else DoStandardWildBattle();}
/* ---------- coppia di allenatori: chi guida e chi lo segue lottano insieme */
static int compagno(void){
 int i;struct E*l=&Z->last;
 if(Z->magic!=0x324b4e4c||!Z->conn||!Z->ini||Z->nb||Z->armed||Z->lead<4||Z->rq_from<4||InTrainerHillChallenge()||CurrentBattlePyramidLocation())return -1;
 for(i=0;i<4;i++)if(peerok(i)&&Z->p[i].lead==ME&&Z->p[i].gen&&Z->p[i].at.g==l->g&&Z->p[i].at.m==l->m)return i;
 return -1;}
static void tipo_solo(void){V32(gBattleTypeFlags)=Z->ta==Z->tb?8:0x8009;}
/* squadre vere degli allenatori; se la coppia e' un allenatore solo (per esempio le gemelle) i suoi Pokemon si dividono in due meta' */
static void squadre(void){
 u8 t[100];u8*e=(u8*)gEnemyParty;static const u8 g[]={1,2,4,3};int i;
 tipo_solo();CreateNPCTrainerParty(e,Z->ta,0);
 if(Z->ta!=Z->tb)CreateNPCTrainerParty(e+300,Z->tb,0);
 else{cp(t,e+100,100);for(i=0;i<3;i++)cp(e+100*g[i],e+100*g[i+1],100);cp(e+300,t,100);}}
/* esperienza: nelle lotte collegate il gioco non la da'. Si aggiunge dopo, fermandosi un punto prima del livello nuovo,
   cosi' mosse ed evoluzioni arrivano normalmente alla lotta successiva */
static void premio(const u32*pid,int vivi_,u32 tot){
 int i,j;static const u8 uno=1;
 for(i=0;i<V8(gPlayerPartyCount);i++){u8*q=(u8*)(gPlayerParty+100*i);int s=GetMonData(q,65,0),l=GetMonData(q,56,0);
  for(j=0;j<6;j++)if(pid[j]&&pid[j]==*(u32*)q)break;
  if(j<6&&s&&s!=412&&l<100){u32 x=GetMonData(q,25,0),mx=V32(EXPT+404*V8(SPECIE+28*s+19)+4*(l+1))-1,n=x+tot/vivi_;if(n>mx)n=mx;if(n>x)SetMonData(q,25,&n);}}
 tipo_solo();V32(gBattleStruct)=(u32)&uno-MOLT;
 i=GetTrainerMoneyToGive(Z->ta);if(Z->ta!=Z->tb)i+=GetTrainerMoneyToGive(Z->tb);else i*=2;
 V32(gBattleStruct)=0;V32(gBattleTypeFlags)=0;AddMoney(SB1()+0x490,i);}
void n_via(void);void n_fine(void);
static void cb_coppia(void){                      /* finita: riprende il percorso normale dopo una lotta con allenatori */
 int o;n_fine();o=V8(gBattleOutcome)&0x7f;
 V16(gTrainerBattleOpponent_A)=Z->ta;V16(gTrainerBattleOpponent_B)=Z->ta==Z->tb?0:Z->tb;tipo_solo();
 V8(gBattleOutcome)=o==1?1:2;CB2_EndTrainerBattle();}
static void t_coppia(u8 id){
 if(!IsBattleTransitionDone())return;
 DestroyTask(id);
 if(Z->p[Z->peer[1]].on){n_via();V32(gMain+8)=(u32)cb_coppia|1;return;}
 Z->armed=0;tipo_solo();CleanupOverworldWindowsAndTilemaps();V32(gMain+8)=CB2_EndTrainerBattle_a|1;SetMainCallback2(CB2_InitBattle_a|1);}
void h_BattleSetup_StartTrainerBattle(void){
 int i,due=V8(gNoOfApproachingTrainers)==2,a=V16(gTrainerBattleOpponent_A);u8 b[18];
 if(a==1024||(!due&&!TRN(a)[24])||(i=compagno())<0){o_BattleSetup_StartTrainerBattle();return;}
 V8(sNoOfPossibleTrainerRetScripts)=V8(gNoOfApproachingTrainers);V8(gNoOfApproachingTrainers)=0;V8(sShouldCheckTrainerBScript)=0;V8(gWhichTrainerToFaceAfterBattle)=0;
 Z->op=4;Z->n=2;Z->me=0;Z->peer[0]=ME;Z->peer[1]=i;Z->ta=a;Z->tb=due?V16(gTrainerBattleOpponent_B):a;Z->sp=0;Z->lv=maxlv();Z->pid=Random()|Random()<<16;
 zr(b,18);b[0]=4;b[1]=2;cp(b+2,Z->peer,4);cp(b+6,&Z->ta,2);cp(b+8,&Z->tb,2);b[12]=Z->lv;cp(b+14,&Z->pid,4);
 reset_link();Z->armed=1;put(START,b,18);
 tipo_solo();PlayBattleBGM();BattleTransition_StartOnField(GetTrainerBattleTransition());CreateTask(t_coppia,1);ScriptContext_Stop();}
void h_HasEnoughMonsForDoubleBattle(void){RES=compagno()>=0?0:GetMonsStateToDoubles();}
void n_tipo(void){                                /* 1 = da solo contro il Pokemon trovato dal capogruppo */
 RES=0;if(Z->op==3&&Z->n==1){Z->armed=0;ZeroEnemyPartyMons();cp((void*)gEnemyParty,PREDA,100);RES=1;}}
void n_armato(void){RES=Z->armed?1:++Z->ask_t>900*vel()?2:0;}
void n_zero(void){Z->ask_t=0;RES=0;}
static const u16 FORTI[]={3,6,9,31,34,59,65,68,94,103,112,121,130,131,134,135,136,143,149,154,157,160,169,181,196,197,212,214,229,230,248,279,282,285,334,359,397,400};
void n_via(void){
 int i,j,f;static const u8 id2[4]={0,2,1,3};
 Z->armed=1;Z->nb=1;Z->lost=0;reset_link();Z->party=1;SavePlayerParty();HealPlayerParty();
 zr((void*)gLinkPlayers,28*5);
 for(i=0;i<Z->n;i++){u8*d=(u8*)(gLinkPlayers+28*i);if(i==Z->me){u8*s=SB2();*(u16*)d=0x4003;cp(d+4,s+0xa,4);cp(d+8,s,8);d[0x10]=d[0x12]=0x81;d[0x13]=s[8];*(u32*)(d+0x14)=0x2211;d[0x1a]=4;}else cp(d,Z->p[Z->peer[i]].lp,28);*(u16*)(d+0x18)=Z->n>=3?id2[i]:i;}
 if(Z->op==7){cp((void*)(gLinkPlayers+84),(void*)(gLinkPlayers+56),28);*(u16*)(gLinkPlayers+84+0x18)=3;}UI=0;V8(0x203f6b2)=0;
 f=2|8;V16(gTrainerBattleOpponent_A)=2048;
 if(Z->op==1)f|=1;
 if(SOLO){                                       /* pari al primo posto, dispari al secondo */
  int k=0,a=0,c=0;f|=1|64;zr(META,300);
  for(i=0;i<V8(gPlayerPartyCount);i++){u8*q=(u8*)(gPlayerParty+100*i);int s=GetMonData(q,65,0);if(!s||s==412)continue;if(k++&1){if(c<3)cp(META+100*c++,q,100);}else if(a<3)V8(gSelectedOrderFromParty+a++)=i+1;}
  while(a<4)V8(gSelectedOrderFromParty+a++)=0;
  ReducePlayerPartyToSelectedMons();}
 else if(Z->op==2||Z->op==3||Z->op==4||Z->op==6||Z->op==7){
  f|=1|64;
  for(i=j=0;i<V8(gPlayerPartyCount)&&j<3;i++){u8*q=(u8*)(gPlayerParty+100*i);int s=GetMonData(q,65,0);if(s&&s!=412)V8(gSelectedOrderFromParty+j++)=i+1;}
  while(j<4)V8(gSelectedOrderFromParty+j++)=0;
  ReducePlayerPartyToSelectedMons();}
 DETTO=RIPRESI=0;
 if(Z->op==2||Z->op==3||Z->op==4){
  f|=256|1<<23;                                  /* 1<<23: due avversari del computer, ognuno con la sua meta' di squadra; senza, si cercano sostituti nella meta' sbagliata */
  V16(gTrainerBattleOpponent_A)=Z->ta;V16(gTrainerBattleOpponent_B)=Z->tb;ZeroEnemyPartyMons();
  if(Z->op==3){f&=~8;for(i=0;i<2;i++)cp((void*)(gEnemyParty+300*i),PREDA,100);}
  else if(Z->op==4)squadre();
  else{u32 r=Z->pid;int nf=sizeof(FORTI)/2,a=(r>>4)%nf;for(i=0;i<6;i++){a=(a+1+(r>>(i*4)&3)+4*(i&1))%nf;r=r*1103515245u+12345;CreateMon((void*)(gEnemyParty+100*i),FORTI[a],Z->lv,20,1,r,0,0);}}}
 V32(gBattleTypeFlags)=f;V8(gReceivedRemoteLinkPlayers)=1;V8(gWirelessCommType)=0;V8(gLinkType)=0x11;V8(gLinkType+1)=0x22;
 if(!COPPIA||Z->me)PlayBattleBGM();
 CleanupOverworldWindowsAndTilemaps();
 V32(gMain+8)=CB2_ReturnToFieldContinueScriptPlayMapMusic_a|1;SetMainCallback2(CB2_InitBattle_a|1);}
void n_fine(void){                                /* 1 vinto 2 perso 3 pari 4 interrotta; SV4 = tipo */
 int w=V8(gBattleOutcome),o=w&0x7f,i,v=0;u32 pid[6],tot=0;
 if(Z->op==4)for(i=0;i<6;i++){u8*q=(u8*)(gPlayerParty+100*i),*e=(u8*)(gEnemyParty+100*i);int s=GetMonData(e,11,0);
  pid[i]=GetMonData(q,11,0)&&GetMonData(q,57,0)?*(u32*)q:0;if(s)tot+=V8(SPECIE+28*s+9)*GetMonData(e,56,0)*3/28;}   /* x1,5 come contro gli allenatori, /7, a meta' fra i due giocatori */
 stop_nb();if(Z->party){Z->party=0;LoadPlayerParty();}
 V32(gBattleTypeFlags)=0;
 if(Z->op==4&&!Z->lost&&o==1){int j;for(i=0;i<V8(gPlayerPartyCount);i++)for(j=0;j<6;j++)if(pid[j]&&pid[j]==*(u32*)(gPlayerParty+100*i))v++;premio(pid,v,tot);}   /* i soldi anche a chi ha tutti i Pokemon esausti */
 Z->warped=1;if(Z->op==4&&!Z->me)return;
 RES=Z->lost?4:Z->op==3&&((w&0x80)||o>3)?5:o>3?2:o;SV4=Z->op;}
void n_preda(void){                               /* fase di cattura: lo stesso Pokemon, indebolito */
 u16 h;ZeroEnemyPartyMons();cp((void*)gEnemyParty,PREDA,100);h=GetMonData((void*)gEnemyParty,58,0)/4;if(!h)h=1;SetMonData((void*)gEnemyParty,57,&h);GetSpeciesName((void*)gStringVar1,Z->sp);}

/* ---------- voce ONLINE del menu: la pagina (o il programma) attorno al gioco crea le lobby */
struct L{volatile u8 host,cmd,st,err,np;volatile u8 code[8];u8 txt[12];};   /* st 0 fuori 1 in corso 2 dentro 3 errore */
#define LB ((struct L*)0x203f700)
void h_BuildNormalStartMenu(void){                 /* come l'originale, con ONLINE prima di ANNULLA (o al suo posto se non c'e' spazio) */
 u8*a=(u8*)sCurrentStartMenuActions;int n=0;
 if(FlagGet(0x861))a[n++]=0;
 if(FlagGet(0x860))a[n++]=1;
 a[n++]=2;if(FlagGet(0x862))a[n++]=3;
 a[n++]=4;a[n++]=5;a[n++]=6;
 if(V8(gPlayerPartyCount))a[n++]=13;
 if(n<8)a[n++]=7;
 V8(sNumStartMenuActions)=n;}
int h_StartMenuExitCallback(void){               /* ANNULLA e ONLINE usano la stessa uscita (senza dissolvenza) */
 RemoveExtraStartMenuWindows();HideStartMenu();
 if(V8(sCurrentStartMenuActions+V8(sStartMenuCursorPos))==13){ScriptContext_SetupScript(S_ONLINE);LockPlayerFieldControls();}
 return 1;}
static void codice(void){u8*d=(u8*)gStringVar1;int i;for(i=0;i<6;i++){int k=LB->code[i];d[i]=k>='A'&&k<='Z'?0xbb+k-'A':0xac;}d[6]=255;d=(u8*)gStringVar2;d[0]=0xa1+(LB->np&7);d[1]=255;}
void n_online(void){RES=!LB->host?0:LB->st==2?2:1;codice();}
static void comando(int k){LB->st=1;LB->err=0;LB->cmd=k;Z->ask_t=0;}
void n_crea(void){comando(1);}
void n_lascia(void){comando(3);}
void n_tasti(void){LB->txt[0]=255;DoNamingScreen(5,LB->txt,0,0,0,CB2_ReturnToFieldContinueScriptPlayMapMusic_a|1);}
void n_codice(void){int i,n=0;for(i=0;i<8&&LB->txt[i]!=255;i++){int k=LB->txt[i];if(k>=0xbb&&k<0xd5)k+='A'-0xbb;else if(k>=0xd5&&k<0xef)k+='A'-0xd5;else continue;if(n<6)LB->code[n]=k;n++;}RES=n==0?2:n==6?1:0;if(n==6)comando(2);}
void n_stato(void){RES=LB->st==2?1:LB->st==3?2:++Z->ask_t>1800*vel()?2:0;if(RES==1)codice();}
void n_errore(void){RES=LB->st==3?LB->err:3;LB->st=0;if(RES==3)LB->cmd=3;}
#include "rivincite.c"
#include "caselle.c"
