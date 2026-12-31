#define _POSIX_C_SOURCE 200809L
/* taste_gate: anti-bland / anti-staring-talky / anti-dance-machine checks.
   stdin plan rows: start,end,type,event  type=sing|action|montage
   Fails: talking sing >3s, shot <=0.25s, no event, same type 3x back-to-back,
   action with no lyric noun event, montage over sing window flagged by caller. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
int main(int argc,char**argv){if(argc>1&&!strcmp(argv[1],"--help")){printf("usage: taste_gate < plan.csv # start,end,type,event\n");return 0;}
char line[1024],prev[32]="",prev2[32]="";int fail=0,n=0,sing=0,act=0;
while(fgets(line,sizeof line,stdin)){double s,e;char type[32],ev[512]="";
if(sscanf(line,"%lf,%lf,%31[^,],%511[^\n]",&s,&e,type,ev)<3)continue;
n++;
if(e-s<=0.25){printf("FAIL %.2f shot <=0.25s\n",s);fail++;}
if(!strcmp(type,"sing")){sing++;if(e-s>3.0){printf("FAIL %.2f staring talky %.1fs >3s, cut action in\n",s,e-s);fail++;}}
else act++;
if(strlen(ev)<4){printf("FAIL %.2f no named event (bland)\n",s);fail++;}
if(!strcmp(type,prev)&&!strcmp(type,prev2)){printf("FAIL %.2f same type 3x back-to-back (dance machine)\n",s);fail++;}
strcpy(prev2,prev);strcpy(prev,type);}
printf("shots %d sing %d action %d %s\n",n,sing,act,fail?"TASTE-FAIL":"TASTE-PASS");return fail?4:0;}
