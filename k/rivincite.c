/* PokéNav: puntini rossi dove un allenatore vuole la rivincita (stessa lista delle chiamate) */
#define RMA (*(u8**)0x203a144)
#define REGMAPPA V8(0x203f7f0)
#define PUNTO 0x7a51
static const u16 ptile[16]={0x1100,0x0011,0x2210,0x0122,0x2221,0x1222,0x2321,0x1222,0x2221,0x1222,0x2221,0x1222,0x2210,0x0122,0x1100,0x0011};
static const u16 ppal[16]={0,0x18a7,0x001f,0x4a7f};
static const u32 poam[2]={0,2<<10};
static const u16 panim[4] __attribute__((aligned(4)))={0,1,0xffff,0};
static const void*const panims[1]={panim};
static void cb_punto(u8*s){                       /* come l'icona del giocatore: segue ingrandimento e scorrimento */
 u8*r=RMA,*g=*(u8**)(r+0x20);s16 x=*(s16*)(s+0x2e),y=*(s16*)(s+0x30);int v=1;
 if(r[0x78]){x=2*x-56-2**(s16*)(r+0x5c);y=2*y-74-2**(s16*)(r+0x5e);}
 if(g&&!((*(u32*)(g+0x1c)&~1)==SpriteCB_PlayerIconMapZoomed_a||(*(u32*)(g+0x1c)&~1)==SpriteCB_PlayerIconMapFull_a))v=0;   /* sta cambiando ingrandimento */
 if(x<-4||x>244||y<-4||y>164)v=0;
 *(s16*)(s+0x20)=x;*(s16*)(s+0x22)=y;s[0x3e]=(s[0x3e]&~4)|(v?0:4);}
void h_CreateRegionMapPlayerIcon(u16 t,u16 p){
 int i,j,n=0;const u8*q=(const u8*)RIVPOS;
 struct{const void*d;u16 a,b;}sh={ptile,32,PUNTO},pl={ppal,PUNTO,0};
 struct{u16 t,p;const void*o,*an,*im,*af;u32 cb;}m={PUNTO,PUNTO,poam,panims,0,panims,(u32)cb_punto|1};
 o_CreateRegionMapPlayerIcon(t,p);
 if(t!=4||REGMAPPA)return;                        /* solo PokéNav, solo Hoenn */
 for(i=0;i<78;i++){
  if(!V8(SB1()+0x9ca+i))continue;
  for(j=0;j<i;j++)if(V8(SB1()+0x9ca+j)&&(q[2*j]+3)/6==(q[2*i]+3)/6&&(q[2*j+1]+3)/6==(q[2*i+1]+3)/6)break;
  if(j<i||n>=52)continue;                         /* uno solo per gli allenatori vicinissimi */
  if(!n){LoadSpriteSheet(&sh);LoadSpritePalette(&pl);}
  j=CreateSprite(&m,q[2*i],q[2*i+1],3);if(j>=64)break;n++;
  {u8*s=(u8*)(gSprites+0x44*j);*(s16*)(s+0x2e)=q[2*i];*(s16*)(s+0x30)=q[2*i+1];cb_punto(s);}}}
void h_FreeRegionMapIconResources(void){
 int i,n=0;for(i=0;i<64;i++){u8*s=(u8*)(gSprites+0x44*i);if((s[0x3e]&1)&&*(u32*)(s+0x1c)==((u32)cb_punto|1)){DestroySprite(s);n++;}}
 if(n){FreeSpriteTilesByTag(PUNTO);FreeSpritePaletteByTag(PUNTO);}
 o_FreeRegionMapIconResources();}
